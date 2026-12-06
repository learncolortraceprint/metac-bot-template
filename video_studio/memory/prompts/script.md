# Script prompt

Inputs: briefing (`python -m studio briefing <channel>`), verified claims from `sources.json`, format.

Write a narration script that:
- Opens with a hook in the first sentence (<= 12 words) that states a specific, TRUE, surprising fact
  or question the video answers. No fake suspense, no "you won't believe".
- Uses only claims marked verified in sources.json; one claim per beat; plain language (grade 6-8).
- Shorts: 35-60 s = roughly 90-150 words, a new beat every 3-4 s, ends on a payoff, not "subscribe".
  Long-form: chapters of 60-120 s each, re-hook at each chapter start, recap at the end.
- One line per beat, written as it will be spoken. Each line maps to one storyboard scene.
- Never states that illustrative stock or AI footage IS the specific subject.
- Follows memory/content_standards.md (no music cues, halal-compliant, respectful).
Output: script.md with a numbered beat list, and for each beat the claim id(s) it relies on.
