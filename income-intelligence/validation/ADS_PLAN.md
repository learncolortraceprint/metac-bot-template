# Google Ads plan: demand test

**Goal:** measure whether Spanish-speaking candidates for the California contractor exam will pre-order at $149.

**Budget:** $400 total, about $20/day for about 3 weeks. Hard-stop at $400.

**Pass/fail thresholds** (from VALIDATION_PLAN.md):

| Metric | Stop | Continue |
|---|---|---|
| Click-through rate | < 2% | ≥ 3% |
| Cost per click / visit | > $3 | ≤ $1.50 |
| Visit → pre-order or waitlist | < 3% | ≥ 8% |
| **Paid pre-orders** | **0–1** | **≥ 5** |

## Campaign settings
- **Type:** Search only. Turn OFF Display Network and Search Partners.
- **Location:** California, "people in or regularly in". Also test Spanish-speaking metros if the budget allows.
- **Languages:** Spanish and English. Many Spanish speakers use Google in English.
- **Bidding:** Maximize clicks with a **max CPC of $2.50** for the first week, then switch to conversions once there are about 5 conversions.
- **Conversion:** the Stripe redirect to `/gracias.html` (pre-order) and waitlist sign-ups.
- **Schedule:** all days.

## Ad group 1: Spanish exam (main)
**Keywords** (phrase and exact match):
- "examen de contratista en español"
- "examen de ley y negocios california"
- "licencia de contratista california en español"
- "curso para licencia de contratista"
- "preguntas examen contratista california"
- "como sacar licencia de contratista en california"
- "examen cslb en español"

## Ad group 2: English searches by Spanish speakers
**Keywords:**
- "california contractor law and business exam spanish"
- "contractor license test in spanish california"
- "cslb exam spanish"

## Negative keywords
gratis, free, pdf, descargar, trabajo, empleo, jobs, salary, lookup, buscar contratista, verificar licencia, complaint, queja, texas, florida, arizona

## Ad copy (Responsive Search Ad, Spanish)
**Headlines** (Google allows up to 30 characters each):
1. Examen de Ley y Negocios CA
2. Curso 100% en Español
3. Prepárese a su Ritmo
4. Preguntas de Práctica Reales
5. Temario Oficial, en Español
6. Reserve a $149 – Reembolsable
7. Para Contratistas en California
8. Estudie Desde su Teléfono

**Descriptions** (Google allows up to 90 characters each):
1. Curso en línea en español para el examen de Ley y Negocios de contratistas de California.
2. Lecciones claras y preguntas originales. Reserve hoy a precio de lanzamiento, 100% reembolsable.

**Policy notes:**
- Don't say "oficial", "aprobado por CSLB" or "garantizado".
- The landing page carries the "not affiliated with CSLB" disclaimer.

## Daily checks (I can analyse exports you send me)
- **Day 3:** if CTR is under 1.5%, rewrite the headlines.
- **Day 7:** if there are 0 pre-orders and more than 150 visits, try the waitlist offer or a $99 price.
- **Day 21:** apply the thresholds and decide.
