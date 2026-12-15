# Autonomous Income Intelligence Engine

Evidence-first research into legitimate, low-maintenance, halal-compatible online income streams.
Nothing here builds, launches, buys or advertises anything: research only, pending owner approval.

| Path | What |
|---|---|
| `RESEARCH_PROTOCOL.md` | Rules every research agent follows (evidence types, access limits, output format) |
| `CAPABILITIES.md` | Phase 1 audit: which tools and sources work in this environment |
| `RESEARCH_LOG.md` | Decisions and progress, so research can resume |
| `seeds/` | Business-model taxonomy and source-access records |
| `raw/` | Unmodified source captures (Firecrawl JSON) |
| `staging/` | Normalised JSONL records produced by parsers and agents |
| `scripts/` | `schema.sql`, `build_db.py` (rebuilds the DB), source parsers |
| `deliverables/` | `RESEARCH_DATABASE.sqlite` and the Phase 8 reports |
| `dashboard/` | Interactive local dashboard (Phase 8) |

Rebuild the database at any time: `python3 -I scripts/build_db.py`
