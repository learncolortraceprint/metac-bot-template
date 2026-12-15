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

## Start here
1. `deliverables/EXECUTIVE_SUMMARY.md`
2. `deliverables/FINAL_RECOMMENDATION.md`
3. `deliverables/VALIDATION_PLAN.md`
4. `dashboard/index.html`: open it in a browser; it works offline.

Other deliverables: `TOP_10_DEEP_ANALYSIS.md`, `COMPETITOR_INTELLIGENCE.md`, `AUTOMATION_ARCHITECTURE.md`, `FINANCIAL_MODELS.xlsx`, `MASTER_OPPORTUNITIES.csv`, `TOP_50_OPPORTUNITIES.csv`, `MASTER_BUSINESS_EVIDENCE.csv`, `NICHES.csv`, `RESEARCH_DATABASE.sqlite`.

Rebuild everything: `bash scripts/rebuild_all.sh && python3 -I scripts/export.py && python3 -I scripts/build_dashboard.py`
