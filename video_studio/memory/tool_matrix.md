# Tool Matrix (audited 2026-12-06)

Status legend: **TESTED** = called successfully in this session; **CONNECTED** = connector live, not
exercised beyond listing; **BLOCKED** = configured but unreachable; **NOT SET UP** = needs your action.

| Capability | Tool | Status | Evidence / notes |
|------------|------|--------|------------------|
| Web research, papers, scraping | Firecrawl MCP | TESTED | 3 searches, 2 credits each |
| Web/news search, brand data | Context.dev MCP | CONNECTED | keyless mode has rate limits |
| YouTube trends, keywords, competitors, TikTok/IG/X trends | vidIQ MCP | TESTED | balance 1,116 credits; 2 channels authorised (Apex Exotic, WaaW Shorts) |
| Stock footage search | vidIQ `find_broll` (Pexels-backed) | TESTED | 4 portrait clips; 2 were off-subject |
| Stock download into container | videos.pexels.com, images.pexels.com, cdn.pixabay.com | TESTED | allowed via new environment "metac-bot-template video studio"; 7.7 MB clip downloaded, assembled, QC passed |
| Pexels / Pixabay direct API | studio.providers.stock | NOT SET UP | needs free API keys; api.pexels.com and pixabay.com are blocked until keys are saved |
| Voiceover | ElevenLabs MCP (Pro, ~540k chars left) | TESTED (voice listing) | narrator voices available, e.g. "Magellan - Deep Documentary Narrator" `CJlEMfhTiz6ruIfdcWB8` |
| Voiceover (alt) | vidIQ `voiceover_generate` | CONNECTED | <=28 credits / 1k chars; per-line timings |
| AI video | ElevenLabs `creative_generate_video` (Veo 3.1, Kling 3/4, Seedance 2.5, Runway Gen-4/4.5, Wan) | CONNECTED | not run (costs credits; needs your OK) |
| AI video (alt) | vidIQ `generate_video` | CONNECTED | not run |
| SFX / ambience | vidIQ `sound_effect_search` / `_generate`; ElevenLabs sfx | PARTIAL | library search returned a server error once; generation not run |
| Editing, transcription, captions | Descript MCP | TESTED | drive connected |
| Storage / memory mirror | Google Drive MCP | TESTED | folder "AI Video Studio" created; memory docs uploaded |
| Thumbnails | vidIQ thumbnail generate/score; Canva MCP | CONNECTED | |
| Assembly, captions, loudness | FFmpeg 6.1 local + studio | TESTED | 4/4 pytest end-to-end tests; real Pexels clip render |
| YouTube analytics | vidIQ channel/video analytics | CONNECTED | |
| YouTube upload | vidIQ `video_upload` (localFile -> curl to GCS) -> `social_post_draft_create` -> `social_post_publish` | PARTIAL | 2026-12-06: file upload + private YouTube draft TESTED on WaaW Shorts; publish step awaiting approval |
| YouTube Data API | studio.providers.youtube | NOT SET UP | googleapis.com reachable; needs API key (reads). Uploads: use vidIQ or Studio |
| Runway API | runway-dev plugin | BLOCKED | proxy refuses api host; **not needed** (Runway models available via ElevenLabs) |
| Apify | apify plugin | BLOCKED | proxy refuses mcp.apify.com; **optional** (vidIQ covers TikTok/IG/X trends) |
| VideoDB | hosted MCP `https://mcp.videodb.io/mcp` (docs.videodb.io) | NOT SET UP | optional; only worth it for searching large own-footage libraries |

## Google Drive mirror
- Folder "AI Video Studio": `1JJDZpkWrIecZx0oMAk-E9Qkp0hSEBW1E` (content_standards.md, tool_matrix.md uploaded)
- Subfolder "Projects": `1LFyLg0qZiL7wuW013UUQ8FmW7kQOFGmV`. Copy each finished project's final.mp4, .srt,
  publish.json, sources.json and qc_report.json here.
