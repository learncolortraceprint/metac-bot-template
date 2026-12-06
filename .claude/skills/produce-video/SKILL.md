---
name: produce-video
description: Run the AI video production pipeline in video_studio/ end to end or step by step - find a topic, research and verify it, script, storyboard, source authentic footage, generate missing scenes, narration, ambience/SFX, assemble with FFmpeg, captions, thumbnail, packaging, QC, and post-publish learning. Use when asked to make, plan, research, edit or optimise a video, Short, Reel or TikTok, or to review how published videos performed.
---

# Produce a video

Working directory: `video_studio/`. CLI: `python -m studio <cmd>` (run from `video_studio/`).
Binding rules: `video_studio/memory/content_standards.md`. Budgets: `video_studio/memory/costs.md`.
Tool status and fallbacks: `video_studio/memory/tool_matrix.md`.

## Hard rules (never skip)
- Read `content_standards.md` and run `python -m studio briefing <channel>` before writing anything.
- No background music in any form. Ambience and SFX only. Mark any music asset `--music` so QC blocks it.
- Every factual claim goes in `sources.json` with sources; QC fails unverified claims.
- AI footage only when no authentic footage of the subject exists; it is labelled on screen and
  `publish.json.ai_disclosure=true`.
- Check every stock search result's preview/title before use: vidIQ `find_broll` returns loosely
  related clips (a search for "axolotl" returned a forest stream). Wrong-subject stock is illustrative only.
- Ask the user before: spending above the per-video cap in costs.md, any AI video generation,
  publishing, uploading, or changing anything on a channel. Quote prices first (`estimate_only`,
  `quoteOnly`, `vidiq_generation_models_list`).
- Log every paid call with `Project.log_cost(tool, action, credits)`.
- Never invent tool results. If a step's tool fails, say so and use the listed fallback.

## Pipeline

| # | Step | Primary tool | Fallback |
|---|------|--------------|----------|
| 1 | Discover topics | vidIQ `vidiq_outliers`, `vidiq_trending_videos`, `vidiq_keyword_research mode=rising`, `vidiq_youtube_video_idea` | Firecrawl search, Context.dev `get-news-search` |
| 2 | Demand & competition | vidIQ `vidiq_keyword_research` (volume/competition), `vidiq_list_competitors`, `vidiq_instagram_tiktok_outlier_search`, `vidiq_x_trending_post_search` | Apify (not connected) |
| 3 | Validate facts | Firecrawl `firecrawl_research_search_papers` / `firecrawl_search` / `firecrawl_scrape`; Context.dev `scholar-search` | WebSearch |
| 4 | Titles & hooks | `vidiq_generate_titles`, `vidiq_score_title`, memory/hooks.md | - |
| 5 | Script | memory/prompts/script.md; `vidiq_before_scripts_outlines_and_edits` | - |
| 6-7 | Storyboard & shot list | memory/prompts/storyboard.md -> `Project.set_scenes()` | - |
| 8 | Authentic footage | `vidiq_find_broll` (Pexels, 1 credit) -> `python -m studio fetch`; `python -m studio stock` once Pexels/Pixabay keys are set | Descript stock via `prompt_project_agent` |
| 9 | AI scenes (labelled) | ElevenLabs `creative_generate_video` (Veo 3.1, Kling, Seedance, Runway Gen-4.x on one account) or `vidiq_generate_video`; prompts/ai_shot.md | - |
| 10 | Narration | ElevenLabs `creative_generate_speech` (channel voice_id from memory) or `vidiq_voiceover_generate` with `scriptLines` (per-line timings feed captions) | - |
| 11 | Ambience & SFX | `vidiq_sound_effect_search` (free) then `vidiq_sound_effect_generate`; ElevenLabs `sfx` node | - |
| 12-13 | Sync & assemble | `python -m studio assemble` (FFmpeg: crop/scale, Ken Burns, AI labels, ducking, -14 LUFS) | `vidiq_compose` (cloud render; never pass `music`) |
| 14 | Captions | built into assemble (burned + .srt); per-line timings from step 10 | Descript `prompt_project_agent` |
| 15 | Thumbnail | `vidiq_generate_thumbnail` -> `vidiq_score_thumbnail` -> `vidiq_youtube_preview` | Canva |
| 16 | Title/description/tags | prompts/packaging.md -> `publish.json` | - |
| 17 | QC & copyright | `python -m studio qc` (must PASS), then `vidiq_video_watch videoUrl=` for a visual review if the user wants it | - |
| 18 | Export | `build/final.mp4` + `.srt`; `python -m studio finish`; copy to Google Drive project folder | - |
| 19 | Publish (user approval) | `vidiq_video_upload` / `vidiq_social_post_*` / YouTube Studio by hand | - |
| 20 | Track & learn | after 48 h and 7 d: `vidiq_video_stats`, `vidiq_channel_analytics`, `vidiq_comment_insights` -> `python -m studio perf ...`, `python -m studio lesson ...`, update hooks.md result | YouTube Data API key reads |

## Asset handling
- Download every asset into the project (`studio fetch`) with source, licence, creator, attribution.
  Signed URLs from MCP tools expire: fetch them right away.
- Generated assets: `--source elevenlabs|vidiq --license "Generated (paid plan, commercial use)"`, add `--ai` for synthetic visuals.
- Stock clips' native audio is dropped by the assembler (protects the no-music rule).

## Single-instruction run
For "find a topic ... prepare everything for publication":
1. Steps 1-2: present 3-5 topic options with data (demand, competition, outlier evidence). Pick the best
   fit for the channel profile yourself unless the user wants to choose.
2. Steps 3-7 autonomously. Show the script, sources and shot list with a cost quote for steps 8-11.
3. After the user's yes on the cost: steps 8-18. Report the QC result, the file, costs and any WARNs.
4. Stop before step 19 and ask.
