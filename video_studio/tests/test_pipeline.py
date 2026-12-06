"""End-to-end test of the local pipeline with synthetic media (no network, no credits)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

import studio.project as project_mod
from studio.assemble import AssemblyError, assemble, probe
from studio.captions import build_cues, chunk_words
from studio.project import Asset, Project
from studio.qc import _loudness, run_qc


def ff(*args: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


@pytest.fixture()
def proj(tmp_path, monkeypatch) -> Project:
    monkeypatch.setattr(project_mod, "PROJECTS_DIR", tmp_path)
    p = Project.create("Test: Axolotl regeneration", channel="apex-exotic", fmt="short")
    a = p.path("assets")
    ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30", "-t", "6", "-pix_fmt", "yuv420p", str(a / "clip1.mp4"))
    ff("-f", "lavfi", "-i", "mandelbrot=size=1280x720:rate=25", "-t", "4", "-pix_fmt", "yuv420p", str(a / "ai1.mp4"))
    ff("-f", "lavfi", "-i", "color=c=teal:size=1600x1200", "-frames:v", "1", str(a / "still.png"))
    au = p.path("audio")
    # Stand-ins: tone bursts for "narration", brown noise for ambience, short click for SFX.
    ff("-f", "lavfi", "-i", "sine=frequency=220:duration=9", "-af", "volume=0.5,apulsator=hz=3", str(au / "narr.wav"))
    ff("-f", "lavfi", "-i", "anoisesrc=color=brown:duration=5:amplitude=0.4", str(au / "amb.wav"))
    ff("-f", "lavfi", "-i", "sine=frequency=1200:duration=0.25", str(au / "click.wav"))
    for aid, rel, kind, src, lic, ai in [
        ("clip1", "assets/clip1.mp4", "video", "pexels", "Pexels License", False),
        ("ai1", "assets/ai1.mp4", "video", "elevenlabs-video", "Generated (paid plan, commercial use)", True),
        ("still", "assets/still.png", "image", "pixabay", "Pixabay Content License", False),
        ("narr", "audio/narr.wav", "audio", "elevenlabs", "Generated (paid plan)", False),
        ("amb", "audio/amb.wav", "audio", "vidiq-sfx", "Generated (vidIQ)", False),
        ("click", "audio/click.wav", "audio", "vidiq-sfx", "vidIQ SFX library", False),
    ]:
        p.add_asset(Asset(id=aid, path=rel, kind=kind, source=src, license=lic, ai_generated=ai,
                          attribution="Video by Test User on Pexels" if src == "pexels" else ""))
    p.set_scenes([
        {"duration": 3.5, "narration": "Axolotls can regrow entire limbs, even parts of their heart.",
         "visual": {"kind": "stock", "asset": "clip1", "start": 1.0}, "on_screen_text": "Regrows limbs",
         "sfx": [{"asset": "click", "at": 0.1, "volume": 0.6}]},
        {"duration": 3.0, "narration": "Scientists study how their cells rebuild tissue.",
         "visual": {"kind": "ai", "asset": "ai1"}},
        {"duration": 2.5, "narration": "They live wild in only one place: lakes near Mexico City.",
         "visual": {"kind": "image", "asset": "still"}},
    ])
    board = p.read_json("storyboard.json")
    board["narration"] = {"asset": "narr", "start": 0.0}
    board["ambience"] = [{"asset": "amb", "volume": 0.2}]
    p.write_json("storyboard.json", board)
    return p


def test_captions_chunking():
    assert chunk_words("[whispers] One two three four five six.", 4) == ["One two three four", "five six."]
    cues = build_cues([{"duration": 2, "narration": "a bb ccc"}, {"duration": 2, "narration": "dddd"}], 2)
    assert cues[0].start == 0 and abs(cues[-1].end - 4) < 1e-9


def test_full_pipeline(proj: Project):
    out = assemble(proj)
    info = probe(out)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    assert (v["width"], v["height"]) == (1080, 1920)
    assert abs(float(info["format"]["duration"]) - 9.0) < 0.3
    assert any(s["codec_type"] == "audio" for s in info["streams"])
    lufs, peak = _loudness(out)
    assert abs(lufs - (-14)) < 1.5 and peak <= -1.0
    assert (proj.path("build/final.srt")).read_text().count("-->") >= 6

    # QC must fail: AI used without disclosure, no claims logged, no publish.json.
    r = run_qc(proj)
    msgs = " ".join(x["message"] for x in r["findings"])
    assert not r["passed"] and "ai_disclosure" in msgs

    proj.add_claim("Axolotls regenerate limbs and parts of the heart",
                   [{"url": "https://example.org/paper", "primary": True}], verified=True)
    proj.add_claim("Wild axolotls live only in the Xochimilco area near Mexico City",
                   [{"url": "https://a.example"}, {"url": "https://b.example"}], verified=True)
    proj.write_json("publish.json", {"title": "How Axolotls Regrow Their Limbs", "ai_disclosure": True,
                                     "description": "Sources...\nVideo by Test User on Pexels\nSome scenes are AI visualisations."})
    r = run_qc(proj)
    assert r["passed"], r["findings"]
    assert r["attributions"] == ["Video by Test User on Pexels"]


def test_music_is_refused(proj: Project):
    a = proj.assets()["amb"]
    a["is_music"] = True
    proj.add_asset(Asset(**{k: v for k, v in a.items()}))
    with pytest.raises(AssemblyError, match="music"):
        assemble(proj)


def test_unlabelled_ai_fails_qc(proj: Project):
    assemble(proj)
    board = proj.read_json("storyboard.json")
    board["scenes"][1]["visual"]["label"] = ""
    proj.write_json("storyboard.json", board)
    r = run_qc(proj)
    assert any("without on-screen label" in x["message"] for x in r["findings"])


def test_puzzle_short_renders_and_passes_qc(tmp_path, monkeypatch):
    from studio.puzzle import PuzzleSpec, make_project
    monkeypatch.setattr(project_mod, "PROJECTS_DIR", tmp_path)
    proj = make_project(PuzzleSpec(odd="🐆", crowd="🐅", title="Level 1: Find the 🐆", seed=1,
                                   footer="Comment your time ⏱️"), channel="waaw-shorts")
    info = probe(proj.path("build/final.mp4"))
    assert abs(float(info["format"]["duration"]) - 8.0) < 0.2
    assert run_qc(proj)["passed"]
