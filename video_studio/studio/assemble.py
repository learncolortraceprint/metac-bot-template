"""FFmpeg assembly: storyboard + assets -> publication-ready MP4 (+ sidecar SRT).

Pipeline
  1. render each scene to a normalised silent segment (scale/crop to format, fps, trim,
     Ken Burns for stills, AI-reenactment label burned in for synthetic depictions)
  2. concat segments losslessly
  3. build the audio: narration + ambience beds (ducked under narration) + positioned SFX.
     Music is refused by design (content standard: no background music).
  4. two-pass loudness normalisation to -14 LUFS / -1.5 dBTP
  5. mux, optionally burn captions, +faststart

Scene schema (storyboard.json):
  {"id": "s01", "duration": 3.5, "narration": "...",
   "visual": {"kind": "stock|ai|image|archive|own|graphic", "asset": "<asset id>",
              "start": 0.0, "label": "AI-generated reenactment", "non_depictive": false},
   "on_screen_text": "optional title card text",
   "sfx": [{"asset": "<id>", "at": 0.2, "volume": 0.8}]}
Project-level audio (storyboard.json top level):
  "narration": {"asset": "<id>", "start": 0.0}
  "ambience":  [{"asset": "<id>", "volume": 0.18, "start": 0, "end": null}]
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from .captions import build_cues, write_srt
from .config import FORMATS, TARGET_LUFS, TRUE_PEAK_DB
from .project import SYNTHETIC_KINDS, Project

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


class AssemblyError(RuntimeError):
    pass


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise AssemblyError(f"ffmpeg failed: {' '.join(cmd[:6])}...\n{p.stderr[-2000:]}")
    return p


def probe(path: Path) -> dict:
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(p.stdout)


def media_duration(path: Path) -> float:
    return float(probe(path)["format"]["duration"])


def _ff_escape_path(p: Path) -> str:
    # For filter arguments (subtitles=, textfile=): escape \ : ' per FFmpeg filter syntax.
    return str(p).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def _render_scene(scene: dict, asset: dict, proj: Project, fmt, out: Path, tmp: Path) -> None:
    W, H, fps = fmt.width, fmt.height, fmt.fps
    dur = float(scene["duration"])
    src = proj.path(asset["path"])
    vis = scene["visual"]
    filters: list[str] = []

    if asset["kind"] == "image":
        frames = max(1, int(round(dur * fps)))
        # Scale up first so zoompan has pixels to work with, then slow push-in (Ken Burns).
        zoom_to = float(vis.get("zoom", 1.12))
        filters.append(f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2}")
        filters.append(
            f"zoompan=z='1+({zoom_to}-1)*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s={W}x{H}:fps={fps}"
        )
        inputs = ["-loop", "1", "-t", f"{dur}", "-i", str(src)]
    elif asset["kind"] == "video":
        start = float(vis.get("start", 0))
        clip_len = media_duration(src) - start
        speed = 1.0
        if clip_len < dur - 0.05:
            # Slow down modestly to fill (<=1.5x stretch); beyond that it is a planning error.
            speed = clip_len / dur
            if speed < 0.66:
                raise AssemblyError(f"scene {scene['id']}: clip too short ({clip_len:.1f}s for {dur}s)")
        # Optional framing: crop_x / crop_y (0-1) place the crop window's centre within the frame,
        # e.g. crop_x=0.7 keeps a subject on the right of a landscape clip. Default: centred.
        cx = min(max(float(vis.get("crop_x", 0.5)), 0.0), 1.0)
        cy = min(max(float(vis.get("crop_y", 0.5)), 0.0), 1.0)
        # Optional "zoom" (>=1, video only) scales up before cropping, e.g. to frame out an edge.
        vz = max(float(vis.get("zoom", 1.0)), 1.0)
        sw, sh = int(round(W * vz / 2)) * 2, int(round(H * vz / 2)) * 2
        filters.append(f"scale={sw}:{sh}:force_original_aspect_ratio=increase")
        filters.append(f"crop={W}:{H}:x='(iw-{W})*{cx}':y='(ih-{H})*{cy}'")
        if speed != 1.0:
            filters.append(f"setpts=PTS/{speed:.4f}")
        filters.append(f"fps={fps}")
        inputs = ["-ss", f"{start}", "-i", str(src)]
    else:
        raise AssemblyError(f"scene {scene['id']}: asset kind {asset['kind']} is not visual")

    # Honest labelling of synthetic depictions; a "label" on any other visual (e.g. illustrative
    # stock that is not the event being described) is drawn the same way.
    if (vis.get("kind") in SYNTHETIC_KINDS and not vis.get("non_depictive")) or vis.get("label"):
        label_file = tmp / f"{scene['id']}_label.txt"
        label_file.write_text(vis.get("label") or "AI-generated reenactment")
        fs = max(22, H // 48)
        filters.append(
            f"drawtext=fontfile={FONT}:textfile='{_ff_escape_path(label_file)}':fontsize={fs}:fontcolor=white"
            f":box=1:boxcolor=black@0.45:boxborderw={fs // 3}:x=w-tw-{fs}:y={fs * 2}"
        )
    if scene.get("on_screen_text"):
        t_file = tmp / f"{scene['id']}_title.txt"
        t_file.write_text(scene["on_screen_text"])
        fs = max(40, H // 22)
        filters.append(
            f"drawtext=fontfile={FONT}:textfile='{_ff_escape_path(t_file)}':fontsize={fs}:fontcolor=white"
            f":borderw={max(2, fs // 14)}:bordercolor=black:x=(w-tw)/2:y=h*0.18"
        )
    filters.append("format=yuv420p")
    run(
        ["ffmpeg", "-y", "-hide_banner", *inputs, "-t", f"{dur}", "-vf", ",".join(filters), "-an",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", str(fps), str(out)]
    )


def _build_audio(proj: Project, board: dict, total: float, assets: dict, out: Path) -> bool:
    """Returns False when the video has no audio at all."""
    inputs: list[str] = []
    chains: list[str] = []
    labels_main: list[str] = []
    idx = 0

    narr_label = None
    narr = board.get("narration")
    if narr:
        a = assets[narr["asset"]]
        inputs += ["-i", str(proj.path(a["path"]))]
        d = int(float(narr.get("start", 0)) * 1000)
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d},asplit=2[narr][narrsc]")
        narr_label = "narr"
        idx += 1

    beds = []
    for i, amb in enumerate(board.get("ambience", [])):
        a = assets[amb["asset"]]
        if a.get("is_music"):
            raise AssemblyError(f"ambience asset {a['id']} is tagged as music: refused by content standards")
        inputs += ["-stream_loop", "-1", "-i", str(proj.path(a["path"]))]
        st = float(amb.get("start", 0))
        en = float(amb.get("end") or total)
        vol = float(amb.get("volume", 0.18))
        d = int(st * 1000)
        chains.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{en - st},"
            f"afade=t=in:d=0.8,afade=t=out:st={max(0, en - st - 1.0)}:d=1.0,volume={vol},adelay={d}|{d}[bed{i}]"
        )
        beds.append(f"[bed{i}]")
        idx += 1

    if beds:
        chains.append(f"{''.join(beds)}amix=inputs={len(beds)}:normalize=0[beds]")
        if narr_label:
            # Duck the ambience under the voice so narration stays intelligible.
            chains.append("[beds][narrsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[bedsd]")
            labels_main.append("[bedsd]")
        else:
            labels_main.append("[beds]")
    elif narr_label:
        chains.append("[narrsc]anullsink")
    if narr_label:
        labels_main.append(f"[{narr_label}]")

    t = 0.0
    sfx_i = 0
    for s in board["scenes"]:
        for fx in s.get("sfx", []):
            a = assets[fx["asset"]]
            if a.get("is_music"):
                raise AssemblyError(f"sfx asset {a['id']} is tagged as music: refused")
            inputs += ["-i", str(proj.path(a["path"]))]
            d = int((t + float(fx.get("at", 0))) * 1000)
            chains.append(
                f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(fx.get('volume', 0.8))},"
                f"adelay={d}|{d}[fx{sfx_i}]"
            )
            labels_main.append(f"[fx{sfx_i}]")
            idx += 1
            sfx_i += 1
        t += float(s["duration"])

    if not labels_main:
        return False
    chains.append(
        f"{''.join(labels_main)}amix=inputs={len(labels_main)}:normalize=0:duration=longest,"
        f"apad,atrim=0:{total}[mix]"
    )
    raw = out.with_name("audio_raw.wav")
    run(["ffmpeg", "-y", "-hide_banner", *inputs, "-filter_complex", ";".join(chains), "-map", "[mix]",
         "-ac", "2", "-ar", "48000", str(raw)])

    # Two-pass loudnorm: measure, then apply linear normalisation with measured values.
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(raw), "-af",
         f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK_DB}:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr, re.S)
    if m:
        meas = json.loads(m.group(0))
        if meas["input_i"] in ("-inf", "inf"):
            shutil.copy(raw, out)
            return True
        af = (f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK_DB}:LRA=11:measured_I={meas['input_i']}"
              f":measured_TP={meas['input_tp']}:measured_LRA={meas['input_lra']}"
              f":measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:linear=true")
    else:
        af = f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK_DB}:LRA=11"
    run(["ffmpeg", "-y", "-hide_banner", "-i", str(raw), "-af", af, "-ar", "48000", str(out)])
    return True


def assemble(proj: Project, burn_captions: bool = True, output_name: str = "final.mp4") -> Path:
    board = proj.read_json("storyboard.json")
    scenes = board["scenes"]
    if not scenes:
        raise AssemblyError("storyboard has no scenes")
    fmt = FORMATS[proj.brief["format"]]
    assets = proj.assets()
    total = sum(float(s["duration"]) for s in scenes)
    if fmt.max_seconds and total > fmt.max_seconds:
        raise AssemblyError(f"{total:.1f}s exceeds {fmt.name} limit of {fmt.max_seconds}s")

    build = proj.path("build")
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build) as td:
        tmp = Path(td)
        segs = []
        for s in scenes:
            aid = s["visual"].get("asset")
            if aid not in assets:
                raise AssemblyError(f"scene {s['id']}: asset '{aid}' not in assets.json")
            seg = tmp / f"{s['id']}.mp4"
            _render_scene(s, assets[aid], proj, fmt, seg, tmp)
            segs.append(seg)
        lst = tmp / "concat.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
        video = tmp / "video.mp4"
        run(["ffmpeg", "-y", "-hide_banner", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)])

        audio = tmp / "audio.wav"
        has_audio = _build_audio(proj, board, total, assets, audio)

        srt = build / output_name.replace(".mp4", ".srt")
        cues = build_cues(scenes, max_words=4 if fmt.height > fmt.width else 8)
        if cues:
            write_srt(cues, srt)

        vf = []
        if burn_captions and cues:
            fs = 15 if fmt.height > fmt.width else 20  # libass units relative to 288p script height
            margin = 70 if fmt.height > fmt.width else 30
            vf = ["-vf", f"subtitles='{_ff_escape_path(srt)}':force_style='FontName=DejaVu Sans,Bold=1,"
                         f"FontSize={fs},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,"
                         f"Outline=2,Shadow=0,Alignment=2,MarginV={margin}'"]
        final = build / output_name
        cmd = ["ffmpeg", "-y", "-hide_banner", "-i", str(video)]
        if has_audio:
            cmd += ["-i", str(audio)]
        cmd += vf
        cmd += ["-map", "0:v"] + (["-map", "1:a", "-c:a", "aac", "-b:a", "192k"] if has_audio else [])
        cmd += ["-c:v", "libx264" if vf else "copy"]
        if vf:
            cmd += ["-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p"]
        cmd += ["-t", f"{total}", "-movflags", "+faststart", str(final)]
        run(cmd)
    proj.set_status("assembled")
    return final
