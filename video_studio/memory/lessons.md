# Lessons Learned

Newest first. Each lesson names the channel (or `all`) and, where possible, the evidence
(a performance row, a QC finding, a comment pattern). Added with `python -m studio lesson`.

<!-- entries -->
- **2026-12-10** [apex-exotic] Early signal (n=3, weak): shorter Shorts with a predator-vs-predator or 'X hunts Y' hook outperform calm fact Shorts on retention and engagement. Aim for 25-32 s and lead with the conflict/surprise. Long-form gets almost no reach at this channel size: stay Shorts-first. Re-test when orca (predator-vs-predator, 35s) and Komodo retention data land. _Evidence: Dec 10 review: 'This Cat Hunts Bears' (25s, predator-vs-predator) 1,494 views, 106% avg view, 2.9% eng, 2 subs; Komodo myth-bust (46s) 1,456 views, 2.2% eng, stalled after 6h; sperm whale sleep (39s) 546 views, 52% avg view; 4-min tiger long-form 16 views_
- **2026-12-09** [waaw-shorts] Spanish and Portuguese 8s puzzles reach ~1K+ within days like English mid-tier videos; worth producing in EN/ES/PT. _Evidence: ES Nivel 1-3 emoji 1.04-1.52K; PT Nivel 1 F/E 1.02K in 3 days; ES 17s quizzes ~1-1.2K_
- **2026-12-09** [waaw-shorts] Emoji Spot It runs ~1-2.3K, second best after Level puzzles. Look-alike pairs (frog/turtle, near-identical faces) beat obvious pairs (dog/cat, car/taxi); keep Spot It as the secondary format with hard pairs. _Evidence: Spot It 8s emoji: L3 frog/turtles 2.3K, kiss faces 2.1K, leopard/tigers 1.55K, ES Nivel 3 frog 1.5K, L6 panda 1.26K, L1 dog/cats 1.04K, L4 car/taxis 1.04K_
- **2026-12-09** [waaw-shorts] 8-second look-alike Level puzzles (letter/digit in a grid) are the channel's engine: 6 of the top 6 videos, 3-10x the 17 s quiz formats. Make most new Shorts this format; drop shape, shadow, zoom and counting quizzes. _Evidence: vidIQ channel_analytics 2026-11-25..12-09: Level 8s letter/digit puzzles L1 10.3K, L5 7.7K, L4 6.4K, L2 4.1K, L8 3.5K, L12 3.5K views; 17s quizzes (shape/shadow/count/pattern/zoom) 120-1.2K; shapes/shadows lowest 120-370_
- **2026-12-08** [apex-exotic] On the verified channel, set the thumbnail at draft time: upload the jpg with vidiq_upload_image (transfer flow, free) and pass thumbnailImageId to social_post_draft_create. Saves the 5-credit update_video_thumbnail call. _Evidence: batch 4, 2026-12-08: thumbnailImageId on social_post_draft_create accepted for 3 drafts on the verified channel_
- **2026-12-08** [apex-exotic] Custom thumbnails: vidiq_update_video_thumbnail needs an HTTPS URL (not a vidIQ imageId). Commit the thumbnail to projects/<p>/thumbnail.jpg, push, and pass the raw.githubusercontent.com URL. 5 credits each; channel must be phone-verified. _Evidence: 2026-12-08: 8 thumbnails set via raw.githubusercontent URLs (repo is public); vidIQ imageIds are rejected by update_video_thumbnail_
- **2026-12-08** [apex-exotic] Working Short format: 30-40 s, hook = myth or surprising fact in the first sentence, 5-7 verified claims, real-frame thumbnail with 2 short lines of text, vidIQ title score 80-91. Validate against stats in the Dec 10 review before changing. _Evidence: Komodo, crocodile, octopus, hippo, owl, chameleon, cheetah Shorts 2026-12-08_
- **2026-12-08** [apex-exotic] Check footage before scripting, then check every clip's frames: Pexels mislabels lookalikes (a gharial as a crocodile, an agamid as a chameleon). When footage is a related species, label it on screen ('Shown: ...' / 'Illustrative: ...'). _Evidence: batches 2-3: 6 of 6 topics chosen after a stock check produced cleanly; 3 lookalike clips caught by frame check (gharial, agamid lizard, water monitor)_
- **2026-12-07** [all] Landscape stock cropped to 9:16 can cut off the subject. Use the storyboard's crop_x/crop_y/zoom (added 2026-12-07) and check frames after assembling. _Evidence: Komodo Short: landscape close-up center-crop cut off the head_
- **2026-12-07** [all] Wikimedia Commons downloads are rate-limited from this cloud server. Plan for the owner to download Commons photos by hand, or retry later; never put channel or owner details in a User-Agent. _Evidence: Commons API + upload.wikimedia.org returned HTTP 429 for every request on 2026-12-07; thumbnails need thumb.wikimedia.org, not allowlisted_
- **2026-12-07** [apex-exotic] Pexels has no real footage of many exotic species (honey badger, shoebill). Check stock BEFORE scripting a topic, and check every clip's frames: 'honey badger' results were a coati and a European badger. _Evidence: find_broll for honey badger/ratel/shoebill returned European badger, coati, ferret, other storks; Komodo returned a likely water monitor_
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
