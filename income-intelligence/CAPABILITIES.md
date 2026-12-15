# Phase 1 — Research capability audit (2026-12-15)

## Works
| Capability | Status | Use in this project |
|---|---|---|
| Python 3.13, pandas 3.0, openpyxl 3.1, SQLite 3.53 (Python module) | ✅ | Database, models, CSV/XLSX export. `sqlite3` CLI is not installed; use Python. |
| Node 22, Playwright + Chromium | ✅ locally | Only for rendering the local dashboard. It can't browse external sites (proxy). |
| WebSearch (built-in) | ✅ free | Main discovery channel; US results; returns snippets and URLs. |
| Firecrawl MCP `firecrawl_scrape` | ✅ ~1 prepaid credit/page | Reads public pages that the proxy blocks (TrustMRR, marketplaces, app stores). Capped at 25 scrapes per agent and ~160 total for Phase 2–3. |
| TrustMRR public AI endpoints | ✅ | `/api/ai`, `/api/ai/discovery`, `/startup/{slug}.md`: payment-provider-verified revenue. Used as its `llms.txt` asks. |
| Parallel subagents | ✅ | Six research agents run in parallel, each with its own staging file. |

## Blocked or not used
| Capability | Status | Reason / workaround |
|---|---|---|
| Direct HTTP (curl, WebFetch) to research sites | ❌ | The session network allowlist blocks them. A request to add hosts was rejected by the environments service. The owner can add hosts in the environment's network settings. Workaround: Firecrawl. |
| Apify MCP | ❌ | Failed to connect (proxy tunnel refused). |
| Exa | ❌ | Not installed. |
| Chrome integration / logged-in browser | ❌ | No user machine attached. Not needed: no login-gated data is used. |
| Google Trends, Meta Ad Library | ❌ | No API access. Trend direction comes from secondary sources. |
| Manifold MCP (SEO, app-store, Amazon, Reddit, ad data) | ⚠️ available, paid | Debits prepaid credits with no confirmation, so it is **not used without owner approval**. It would greatly improve demand and CAC evidence in the validation phase. |
| Firecrawl agent, Alexandria paid data, people enrichment | ⚠️ paid | Not used. |

## Spending
No purchases, subscriptions or accounts. The only consumable is existing Firecrawl prepaid credits (scrape-only, capped). Usage is logged in `RESEARCH_LOG.md`.
