# Storyboard / shot-list prompt

For every script beat produce one scene object for storyboard.json:
  {id, duration (s, 3-4 for Shorts), narration, visual:{kind, query_or_prompt, asset(after sourcing),
   start, label (AI only), non_depictive}, on_screen_text (optional, <= 5 words), sfx:[{query, at}]}
Visual sourcing order (stop at the first that is accurate):
  1. own footage   2. stock of the EXACT subject (Pexels/Pixabay/vidIQ find_broll)
  3. stock of the habitat / context (illustrative)   4. archival public-domain
  5. AI generation (labelled) only for things no camera captured: reconstructions, deep time,
     microscopic or hypothetical scenes.
Also list ambience beds for the whole video (habitat sound, 0.12-0.22 volume) and 2-6 SFX moments.
No music in any form.
