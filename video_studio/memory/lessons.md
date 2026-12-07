# Lessons Learned

Newest first. Each lesson names the channel (or `all`) and, where possible, the evidence
(a performance row, a QC finding, a comment pattern). Added with `python -m studio lesson`.

<!-- entries -->
- **2026-12-07** [waaw-shorts] Batches 2-4 dropped the Etsy + free-sampler links batch 1 had; restored from batch 5. _Evidence: descriptions of batch 1 vs batches 2-4_
- **2026-12-07** [waaw-shorts] Top Shorts are look-alike digit/letter pairs: 9-in-6s 10.3K, N-in-Ms 7.7K, B-in-8s 6.4K, Q-in-Os 4.1K, 8-in-3s 3.5K vs ~1K for emoji Spot It and 5-second quizzes. Older uploads had more days, so batch 5 tests 5 look-alike + 2 Spot It; compare at equal age. _Evidence: channel analytics 2026-11-20..12-07, 50 videos_
- **2026-12-06** [waaw-shorts] Short "find the odd one" puzzles (6-8 s) beat every other format by 40-50x; ABC, math and long compilations underperform. Evidence: vidIQ audit, 20 sampled Shorts, 30 days.
- **2026-12-06** [waaw-shorts] Subscribers per 1K views are about 1.1: views come from the feed, not from series loyalty. Test numbered series + playlists + pinned "next level" comment.
- **2026-12-06** [all] System set up. Measure first: a lesson needs evidence from at least 3 videos before it changes the defaults.

- 2026-12-06 (Apex Exotic): YouTube refused an upload with "limitReached" on the new, unverified Apex Exotic channel (vidIQ holds retries ~18 h). Verify the channel in YouTube Studio (phone verification) to raise the daily upload limit; schedule Apex uploads with allowDeferral so vidIQ waits instead of failing.

## 2026-12-07 WaaW: batch 6 + long-form + cross-posting
- vidIQ publish: upload -> poll uploadId until "ready" -> draft -> publish. Drafts fail if upload not ready.
- Worker restarts drop in-flight publish calls ("did not run"): re-call with same postId+revision; it is idempotent.
- Hindi/Arabic need fonts-noto-core (apt) in each new container; Devanagari font lacks "·" and Latin letters.
- One draft can carry Instagram + TikTok destinations; TikTok needs owner-chosen privacy/comment/music flags (in channel yaml).
- Long-form 16:9 renders with PuzzleSpec(fmt="long"): 30 rounds = 301 s, ~77 s render time, 8 MB.
- 2026-12-07 coordination with the other WaaW session (binding): never reuse "Level/Nivel/Nível/Niveau/लेवल" numbers (main
  series owns them); digit puzzles run as "Number Hunt" (EN) / Caza de Números / Caça aos Números / Chasse aux Chiffres /
  नंबर खोज / صيد الأرقام / Săn Số / Berburu Angka. No "1%/99%" hooks, no Gumroad link (shows owner's name; Etsy only),
  no music, no women, no pigs, no holiday/Santa, no AI labels on these. Spot It emoji series in FR/IT/HI belongs to the other
  session. Winners: 8 s puzzles (6 s search + 2 s reveal, no end card). Losers: phonics, worksheets, mazes, shape quizzes, 17 s+.
