# AI shot prompt (only after stock search failed)

Grounding first: collect 2-3 authentic reference photos/descriptions of the subject (Firecrawl /
Pexels) and note real-world details: correct species markings, scale, habitat, lighting, region.
Prompt template:
  "<shot type> of <subject with accurate physical details>, in <real habitat/location detail>,
   <time of day/light>, <camera movement>, natural documentary look, realistic proportions,
   no text, no people unless specified"
Generate the cheapest model that can do it (draft), review, then upscale/regenerate only the keepers.
Always estimate cost first (ElevenLabs `estimate_only`, vidIQ `quoteOnly`). Mark the asset ai_generated.
Never depict prophets or companions; avoid realistic depictions of real identifiable people.
