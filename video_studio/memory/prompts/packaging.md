# Title, description, tags, thumbnail

Title: <= 60 chars, specific, truthful, front-loads the keyword found in vidIQ keyword research.
  Generate 5 options with vidiq_generate_titles, score with vidiq_score_title, pick the best HONEST one.
Description: 2-line summary with the keyword, sources list (from sources.json), stock credits
  (QC attributions list), AI disclosure line if AI used ("Some scenes are AI visualisations."), chapters for long-form.
Tags: 5-12 from keyword research; no competitor channel names.
Thumbnail: one clear subject, <= 3 words of text, high contrast; must depict what the video shows.
  vidiq_generate_thumbnail -> vidiq_score_thumbnail; if AI-made and depicting a real subject,
  keep it faithful (no fake features).
Write publish.json: {title, description, tags, thumbnail, ai_disclosure, made_for_kids:false, schedule}.
