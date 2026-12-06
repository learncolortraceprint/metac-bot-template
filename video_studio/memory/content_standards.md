# Content Standards (binding on every video)

Read before writing any script. The QC gate (`python -m studio qc`) enforces the mechanical parts;
the rest is a human and editorial responsibility.

## Truth and accuracy
1. No lies, fabricated facts, invented quotes, invented statistics or invented sources.
2. Every factual claim in the narration is logged in `sources.json` and **verified**:
   two independent reliable sources, or one primary source (peer-reviewed paper, official
   statistics body, government or institution's own page). QC blocks unverified claims.
3. If sources disagree, say so in the script or drop the claim. Round numbers honestly.
4. Prefer primary sources: papers (Firecrawl research tools), official data, museum and university
   pages, then reputable news. Never cite another YouTube video, a content farm or an AI summary as a source.
5. Dates matter: record the access date; re-check anything time-sensitive before publishing.

## Honest visuals
6. Authentic footage first whenever factual accuracy matters (real animal, real place, real event).
7. AI-generated footage is never presented as documentary evidence. Synthetic depictions carry an
   on-screen label ("AI-generated reenactment" or "AI visualisation"); QC blocks unlabelled ones.
8. Stock footage that is *not* of the exact subject (e.g. a generic lion for a specific named lion)
   is illustrative: the narration must not imply it is the actual subject.
9. When AI footage is used, enable YouTube's "altered or synthetic content" disclosure (and the
   TikTok/Instagram AI label). QC requires `publish.json.ai_disclosure = true`.

## Packaging
10. No deceptive clickbait: the title and thumbnail promise only what the video delivers.
    Curiosity is fine; false promises, fake shock and misrepresented thumbnails are not.

## Sound
11. **No background music. Ever.** This includes "royalty-free" music beds, music-generator output
    and stock clips whose native audio contains music (mute those clips).
12. Allowed: narration, natural ambience (wind, water, forest, city), foley and sound effects.
    Assets are tagged `is_music`; QC fails if any music asset is used.

## Rights
13. Only licensed media: Pexels License, Pixabay Content License, own footage, assets generated
    on accounts whose terms grant commercial use (ElevenLabs paid plan, vidIQ, Runway paid plan),
    public domain with proof. Never rip clips from YouTube/TikTok/Instagram or other creators.
14. Credit stock creators in the description even where the licence does not require it.
15. Do not copy other creators' scripts, structures beat-for-beat, thumbnails or branding.
    Competitor research informs *what* audiences want; the execution must be original.

## Islamic and halal principles
16. No promotion or positive depiction of alcohol, pork, gambling, interest-based finance,
    immodesty or nudity, fortune telling / astrology, or mockery of religion.
17. Wildlife and nature content: show predation factually without gratuitous gore; avoid
    sexualised framing.
18. Food content: halal ingredients only; if a dish traditionally contains a haram ingredient,
    use a halal substitute and say so.
19. Avoid depicting prophets or companions in any form (including AI imagery).
20. Respectful, family-friendly language. QC flags sensitive terms for a human decision.

## Approval gates (never skipped)
- Spending beyond the per-video budget in `memory/costs.md`.
- Publishing anything publicly: always a human "yes" on the final file, title, description,
  thumbnail and disclosures.
