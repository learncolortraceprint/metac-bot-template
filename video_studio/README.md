# AI Video Production Studio

Semi-autonomous pipeline: topic → research → verified script → storyboard → authentic footage →
labelled AI fill-ins → narration → ambience/SFX → FFmpeg assembly → captions → thumbnail →
packaging → QC/compliance gate → (your approval) → publish → performance learning.

Say to Claude: *"Find a high-potential topic for Apex Exotic and prepare a Short for publication."*
The `produce-video` skill (`.claude/skills/produce-video/SKILL.md`) runs the steps and stops for
your approval before paid AI generation and before publishing.

## Architecture

```
            Claude (orchestrator, produce-video skill)
   ┌──────────────┬──────────────┬───────────────┬──────────────┐
 Research       Strategy        Creation         Packaging     Memory
 Firecrawl      vidIQ trends,   ElevenLabs voice vidIQ titles,  memory/ (git)
 Context.dev    keywords,       + video models,  thumbnails,    Google Drive mirror
 (papers,news)  competitors,    vidIQ voice/SFX, scoring        Descript drive
                TikTok/IG/X     Pexels via vidIQ
                    └───────────────┬───────────────┘
                      video_studio/ (this folder, deterministic)
          project files · provenance manifest · FFmpeg assembly · captions
          loudness · AI labels · QC/compliance gate · costs · lessons
```

Cloud tools are reached as MCP connectors (no API keys stored here). Local Python does what
must be reproducible and auditable.

## Recommended stack (and what to drop)

| Need | Use | Instead of | Why |
|------|-----|-----------|-----|
| Trends, keywords, competitors, social trends | **vidIQ** (have it) | Apify | vidIQ already covers YouTube, TikTok, Instagram, X outliers; Apify adds cost and maintenance |
| Research and fact checks | **Firecrawl** (have it) + Context.dev | - | paper search, scraping, citations |
| Voice | **ElevenLabs Pro** (have it) | - | best narration quality; one fixed voice per channel |
| AI video | **ElevenLabs creative models** (Veo 3.1, Kling, Seedance, Runway Gen-4.5) or vidIQ | a separate **Runway** subscription | same Runway models available without another plan; pick model per shot |
| Stock footage | **Pexels + Pixabay** (free) | paid stock | free licences cover commercial use; credit creators anyway |
| SFX/ambience | vidIQ library (free search) + generation; ElevenLabs SFX | - | |
| Edit / assemble | **FFmpeg + this studio** | Descript for every video | free, scriptable, consistent; Descript kept for transcript edits and quick fixes |
| Video search/indexing | skip **VideoDB** for now | - | worth it only once you have hours of your own footage to search |
| Storage/memory | git (`memory/`) + **Google Drive** mirror | - | |

**Challenge to the brief.** Twelve tools overlap heavily. Paying for vidIQ + ElevenLabs Pro covers
nearly everything. Add Runway, Apify or VideoDB only when a specific video needs something
those two can't do.

## Quick start

```bash
cd video_studio
python -m studio doctor                       # tools, keys, network
python -m studio briefing apex-exotic         # memory pack before a new video
python -m studio new "Why axolotls never grow up" --channel apex-exotic --format short
python -m studio fetch <project> <mp4-url> --id s01 --kind video --source pexels \
    --license "Pexels License" --creator "Name" --attribution "Video by Name on Pexels"
python -m studio assemble <project>           # build/final.mp4 + final.srt
python -m studio qc <project>                 # must PASS before publishing
python -m studio finish <project>             # costs -> memory/costs.csv
python -m pytest -q                           # end-to-end tests (synthetic media, free)
```

## What you need to do

1. **Fill in channel profiles**: TODOs in `memory/channels/*.yaml` (niche, audience, promise,
   voice_id). Suggested narrator: ElevenLabs "Magellan - Deep Documentary Narrator".
2. **Free API keys** (optional; vidIQ find_broll works without them):
   Pexels https://www.pexels.com/api/ and Pixabay https://pixabay.com/api/docs/. Ask Claude to set them up:
   it opens a secure form, so the key never appears in chat or git.
3. **YouTube Data API key** (optional, analytics reads): Google Cloud console → enable YouTube Data API v3 → API key.
4. Approve the first paid test video (≈40-80 vidIQ credits for a stock-only Short).

Retention, CTR and audience demographics need YouTube Analytics, which needs OAuth with your
channel; vidIQ already provides it for authorised channels.
