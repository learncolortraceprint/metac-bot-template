# Lessons Learned

Newest first. Each lesson names the channel (or `all`) and, where possible, the evidence
(a performance row, a QC finding, a comment pattern). Added with `python -m studio lesson`.

<!-- entries -->
- **2026-12-06** [waaw-shorts] Short "find the odd one" puzzles (6-8 s) beat every other format by 40-50x; ABC, math and long compilations underperform. Evidence: vidIQ audit, 20 sampled Shorts, 30 days.
- **2026-12-06** [waaw-shorts] Subscribers per 1K views are about 1.1: views come from the feed, not from series loyalty. Test numbered series + playlists + pinned "next level" comment.
- **2026-12-06** [all] System set up. Measure first: a lesson needs evidence from at least 3 videos before it changes the defaults.

- 2026-12-06 (Apex Exotic): YouTube refused an upload with "limitReached" on the new, unverified Apex Exotic channel (vidIQ holds retries ~18 h). Verify the channel in YouTube Studio (phone verification) to raise the daily upload limit; schedule Apex uploads with allowDeferral so vidIQ waits instead of failing.
