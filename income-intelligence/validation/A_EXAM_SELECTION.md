# Experiment A: which exam to build a prep course for (desk research, $0)

**Date:** 2026-12-18. **Status:** desk research done. No accounts were opened, no money spent, nobody contacted.
**Companion file:** `A_exam_shortlist.csv` has one row per shortlisted exam, with every score, figure and source URL.

**Recommendation in one line:** start with the **California CSLB "Law and Business" exam in Spanish**. About 6,853 Spanish attempts were made in 2025 and only 28% passed (official). Contractors already pay $295–$1,145 for English prep. The official blueprint is public, and there is very little online Spanish prep.

---

## 1. Method

1. **Long list (28 exams):** drawn from `NICHES.csv` / `TOP_10_DEEP_ANALYSIS.md` and from licensing-board searches. It covers trades, food safety, real estate, insurance, health care, PR-specific exams and Spanish-language versions of US exams (Section 2).
2. **Exclusions applied before scoring** (rules from `VALIDATION_PLAN.md`):
   - a strong free official course exists (EPA 608/SkillCat; TSBPE's own Spanish review course);
   - TCF Canada;
   - the course itself would need accreditation (ANAB food handler, EPA RRP/asbestos, CA guard card);
   - the exam is hands-on, so an online course cannot replace the training.
3. **Shortlist of 15, scored 1–5 on 7 criteria** (maximum 35):

| Criterion | 5 means | 1 means |
|---|---|---|
| Legal compulsion | licence required by law to work | voluntary credential |
| Annual candidates | ≥15k attempts/yr | <1k or not found |
| Pass rate | ≤30% (high need for prep) | ≥75% |
| Prep gap | few or weak products in the target language | many strong products, or a free official course |
| Price ceiling | ≥$250 prep sells | <$50 |
| Outline public | official blueprint with weights | not found |
| Spanish gap | Spanish exam exists and Spanish pass rate is far below English | no gap or no Spanish exam |

4. **Gate:** the plan sells at $99–199. An exam whose evidenced price ceiling scores below 3 is ranked after every exam that passes the gate, whatever its total.
5. **Evidence labels:** **official** (board, regulator or exam vendor); **third-party estimate** (prep sites, blogs); **list price** (a vendor's public price). If a figure was not found it says "not found". A score given without a hard figure is a judgement and is marked as such in the CSV.

**Tool use:**
- About 45 web searches.
- 6 Firecrawl scrapes (limit 12), all on official documents: TDLR electrician statistics, TDLR cosmetology statistics, the CSLB 2025 Accomplishments report, the TDI/Pearson VUE 2024 summary, and the CSLB Law study guide.
- WebFetch was blocked by the sandbox network for ca.gov, texas.gov and pearsonvue.com, so official PDFs were read through Firecrawl.

---

## 2. Long list (28) and why each was dropped or kept

| # | Exam | Result |
|---|---|---|
| 1 | CSLB Law & Business, Spanish (CA) | **Shortlisted** |
| 2 | Texas Life/Accident/Health and Life Agent, Spanish | **Shortlisted** |
| 3 | Texas Journeyman Electrician | **Shortlisted** |
| 4 | Cosmetology written exam, TX/CA (Spanish) | **Shortlisted** |
| 5 | Florida 2-15 Life & Health | **Shortlisted** |
| 6 | Florida Real Estate Sales Associate | **Shortlisted** |
| 7 | Pesticide applicator core (state exams) | **Shortlisted** |
| 8 | ServSafe Food Protection Manager (Spanish) | **Shortlisted** |
| 9 | PTCE Pharmacy Technician | **Shortlisted** |
| 10 | ISA Certified Arborist | **Shortlisted** |
| 11 | National Home Inspector Exam | **Shortlisted** |
| 12 | Backflow assembly tester | **Shortlisted** (hands-on exam, flagged) |
| 13 | NHA phlebotomy (CPT) | **Shortlisted** |
| 14 | Texas Journeyman Plumber (TSBPE) | Shortlisted, then **excluded**: TSBPE publishes a free review course, including in Spanish |
| 15 | Puerto Rico PCMAS teacher test | **Shortlisted** (PR angle) |
| 16 | EPA 608 | Excluded (free SkillCat course, as the plan says) |
| 17 | TCF Canada | Excluded (as the plan says) |
| 18 | Spanish food-handler card | Excluded: a handler course needs ANAB accreditation. The DB evidence ($22–40k/mo) is for this product type, so it cannot be copied cheaply |
| 19 | EPA Lead RRP / asbestos / mold courses | Excluded: the training must come from an accredited provider; TX mold technician had only 104 candidates in FY2025 (official, TDLR via search) |
| 20 | CA security guard (BSIS) | Excluded: licence is training-hours based, price ceiling is low |
| 21 | CDL knowledge / HazMat endorsement in Spanish | Excluded: policy risk. Texas ended Spanish CDL knowledge tests on 2026-06-01 under FMCSA English-proficiency alignment (official, dps.texas.gov) |
| 22 | US citizenship civics test | Excluded: free official USCIS material |
| 23 | CA notary public exam | Dropped: no pass-rate or volume figures published (not found) |
| 24 | Texas real estate sales agent | Dropped: crowded; no Spanish data found |
| 25 | Texas structural pest-control technician | Dropped: 81.7% pass rate in FY2020 (official, TDA) |
| 26 | CNA state exam (NNAAP) | Dropped: needs a state-approved training programme; the Spanish option is mainly oral |
| 27 | PR perito electricista reválida | Dropped: pass-rate and volume data not found |
| 28 | PR real-estate broker/salesperson | Dropped: no data, and Ley 102-2025 may loosen requirements (metro.pr, May 2026) |

---

## 3. Scored shortlist

| Rank | Exam | Compulsion | Candidates | Pass rate | Prep gap | Price | Outline | Spanish gap | **Total /35** | Price gate |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **CSLB Law & Business – Spanish (CA)** | 5 | 4 | 5 | 4 | 5 | 5 | 5 | **33** | pass |
| 2 | **TX Life/Accident/Health + Life Agent – Spanish** | 5 | 3 | 5 | 2 | 4 | 5 | 5 | **29** | pass |
| 3 | **TX Journeyman Electrician** | 5 | 5 | 5 | 2 | 4 | 4 | 3 | **28** | pass |
| 4 | FL 2-15 Life & Health | 5 | 5 | 3 | 1 | 4 | 5 | 3 | 26 | pass |
| 5 | FL Real Estate Sales Associate | 5 | 5 | 4 | 1 | 3 | 4 | 2 | 24 | pass |
| 6 | PTCE Pharmacy Tech | 3 | 5 | 2 | 1 | 3 | 3 | 1 | 18 | pass |
| 7 | ISA Certified Arborist | 2 | 2 | 3 | 1 | 5 | 3 | 2 | 18 | pass |
| 8 | Backflow tester | 4 | 1 | 2 | 2 | 4 | 3 | 2 | 18 | pass |
| 9 | NHIE home inspector | 4 | 2 | 2 | 2 | 3 | 3 | 1 | 17 | pass |
| 10 | Cosmetology written TX/CA – Spanish | 5 | 5 | 4 | 4 | 2 | 4 | 5 | 29 | **fail** |
| 11 | Pesticide applicator core | 5 | 2 | 5 | 2 | 2 | 4 | 3 | 23 | fail |
| 12 | ServSafe Manager – Spanish | 4 | 3 | 3 | 3 | 1 | 4 | 3 | 21 | fail |
| 13 | NHA phlebotomy | 2 | 5 | 1 | 1 | 2 | 3 | 2 | 16 | fail |
| 14 | PR PCMAS | 5 | 1 | 1 | 3 | 2 | 3 | 1 | 16 | fail |
| 15 | TX Journeyman Plumber | 5 | 3 | 2 | 1 | 4 | 4 | 2 | 21 | **excluded** |

### Key figures behind the top scores (all official unless marked)

| Exam | Volume | Pass rate | Source |
|---|---|---|---|
| CSLB Spanish Law & Business | 6,853 in 2025 (the report calls these both "candidates" and "exam count", so retakes may be included) | 26% before the Nov-2024 English/Spanish toggle, 28% after | [CSLB 2025 Accomplishments](https://cslb.ca.gov/Resources/Reports/AccomplishmentsActivities/Accomplishments2025.pdf) |
| CSLB Spanish B (General Building) | 1,869 in 2025 | 16% → 26% | same |
| CSLB, all exams | 59,027 exams; 39,654 licence applications (2025) | English L&B pass rate **not found** | same |
| TX Life/Accident/Health, Spanish | 3,184 graded, Jan–Aug 2024 | 33% (English: 52%) | [TDI / Pearson VUE 2024 summary](https://www.pearsonvue.com/content/dam/VUE/vue/en/documents/clients/tx-insurance/2024-summary.pdf) |
| TX Life Agent, Spanish | 3,049 graded, Jan–Aug 2024 | 27% | same |
| TX Journeyman Electrician (3 rows) | 17,109 attempts, FY2025 | 20.6–27.5% | [TDLR FY2025](https://www.tdlr.texas.gov/electricians/elecExamStats2025.htm) |
| TX Cosmetology Operator Written | 21,331 attempts, FY2025 | 49.05% | [TDLR FY2025](https://www.tdlr.texas.gov/barbering-and-cosmetology/individuals/examinations/exam-stats-2025.htm) |
| CA cosmetology written, Spanish | volume not found | 22% in 2022 | CA Board memo, read from a search snippet: [barbercosmo.ca.gov](https://www.barbercosmo.ca.gov/about_us/meetings/materials/20230123item11.pdf) |
| FL 2-15 Life & Health | 33,218 administrations, 2025 | not found (third-party: 53% first-time) | [DFS 2025](https://myfloridacfo.com/docs-sf/insurance-agents-and-agency-services-libraries/agents-docs/licensure/education/reports/annual-exam-report-2025.pdf) |
| PTCE | 49,253 exams, 2025 | 69% | [PTCB](https://ptcb.org/wp-content/uploads/2026/01/2025-Progress-Report.pdf) |

---

## 4. Top 3

### #1 California CSLB Law & Business exam, Spanish version (33/35)

- **Compulsion:**
  - Every California contractor licence needs this exam.
  - Some limited classifications need only this exam.
  - CSLB says no school is required, so there is no accreditation barrier.
- **Demand:**
  - 6,853 Spanish attempts in 2025 at a 28% pass rate, i.e. roughly 7 in 10 fail (official).
  - The 2-point gain after CSLB added the side-by-side English/Spanish toggle shows the language is only part of the problem; the content is the bigger part. That is the gap a course can fill.
- **Willingness to pay:**
  - Applicants also post a $15,000 bond (CSLB Spanish guide) and pay a $450 application fee (school site, unverified).
  - English prep sells at $295 (home study), $495 (online), $695 (bundle) and from $1,145 at UCLA Extension (list prices).
- **Competition in Spanish:**
  - RocketCert "Law and Business Online Exam Prep (Español)": price unclear ($199 shown struck through next to $0), plus a $39 Spanish booklet. The Spanish version lacks the audio and video of the English one.
  - Zack Academy: Spanish in-person 8-hour class.
  - Contractors Intelligence School: has a Spanish app page and advertises "Se habla español".
  - No Spanish app or course with visible reviews was found.
  - CSLB's free Spanish study guide is only an outline plus 3 sample questions.
  - CSLB's 12 Spanish workshops cover the licensing process, not exam content.
- **Upsell:** Spanish trade exams, starting with Spanish B General Building (1,869 attempts, 26% pass).
- **Risks:**
  - California-only.
  - Labour, lien and Cal/OSHA content needs a refresh each year.
  - An expert licensed in California is required.
  - Google Ads cost per click (CPC) was not measured.
  - "6,853 candidates" may count retakes.

### #2 Texas insurance: Life, Accident & Health and Life Agent in Spanish (29/35)

- Spanish takers pass at 33% and 27%, against 52% for the English Life/Accident/Health exam (official).
- About 6,200 Spanish attempts in 8 months across the two exams (official). The full-year figure was not found.
- Texas requires no prelicensing course. The content outline is public.
- **Weakness:**
  - Funded incumbents already sell Spanish prep: Kaplan $169, ExamFX with an English/Spanish toggle, Xcel, and the Prep99 app.
  - In 2026 most Spanish takers were repeaters (third-party reading of Pearson VUE data).
- **Positioning if chosen:** a cheaper, Spanish-first course for people retaking the exam.

### #3 Texas Journeyman Electrician (28/35)

- The largest volume of failing candidates found: 17,109 journeyman attempts in FY2025, with a 20.6–27.5% pass rate (official).
- Prep sells at $199–$350 (list prices).
- Many English incumbents (Classes4Contractors, 1 Exam Prep, RocketCert, Mike Holt).
- It is unresolved whether TDLR/PSI offer the exam in Spanish. An IEC Fort Worth Spanish-taught class states the state exam is in English.
- Needs a master electrician as subject expert.

**Strongest Spanish volume play, but fails the price gate:** cosmetology written exams in Texas and California. Texas had 21,331 operator written attempts at 49%, and California's Spanish pass rate was 22% in 2022 (both official). Prep sells for about $40/month (Mometrix), so a $99–199 course is unlikely to sell. Revisit only with a ~$39–49 product.

---

## 5. #1 detail: CSLB Law & Business in Spanish

### 5a. Ten high-intent Google search keywords (to test in the Week 3–6 ad smoke test)

Search volumes and CPCs: **not found**. There was no free Keyword Planner access in this run. Check them in Google Keyword Planner when the owner's Ads account exists.

1. examen de ley y negocios cslb en español
2. curso para examen de contratista california en español
3. examen de licencia de contratista california en español
4. preguntas del examen de ley y negocios california
5. examen de práctica ley y negocios cslb
6. cómo pasar el examen de contratista en california
7. clases para licencia de contratista en español en línea
8. licencia de contratista california curso online español
9. california law and business exam in spanish
10. cslb law and business practice test spanish

Negative keywords to add: "gratis", "pdf", "trabajo", "empleo", "renovar", "verificar licencia".

### 5b. Course outline sketch, built on the public CSLB blueprint

Source: [CSLB Law & Business Study Guide](https://cslb.ca.gov/Resources/StudyGuides/LawStudyGuide.pdf) (official; the Spanish guide has the same content per CSLB).

- **Exam format** (from the guide): closed book, multiple choice with 4 options, one BEST answer, some calculations (a calculator is provided), no penalty for guessing.
- **Number of exam questions:** not found in the guide.
- **Product shape:**
  - Every lesson and question shown in Spanish with a one-tap English toggle, to match the real exam's toggle.
  - Content written from primary public sources only: the Labor Code, Cal/OSHA Title 8, IRS Publication 15, the DIR Public Works Manual, EDD DE 44, and the CSLB statute text.
  - Do not copy the LexisNexis reference book or any real exam questions.

| Module | Blueprint weight | Contents |
|---|---|---|
| 0. How the exam works | – | Application steps, PSI scheduling, Spanish toggle, 18-month window, test strategy |
| 1. Business Organization & Licensing | 13% | Company types, licence classes, qualifiers, advertising rules, subcontracting, unlicensed-work penalties |
| 2. Business Finances | 15% | Cash management, budgets, job costing vs G&A, depreciation, taxes, financial statements (with worked math) |
| 3. Employment Requirements | 20% | Hiring (I-9, DE 34), employee vs contractor, wage/hour, payroll deposits and records, training and supervision |
| 4. Insurance & Liens | 12% | Workers' comp, liability and bonds, mechanics' liens, preliminary notices, stop-payment notices |
| 5. Contract Requirements & Execution | 21% | Bidding, home-improvement contract rules, down-payment limits, change orders, payments, project control, arbitration |
| 6. Public Works | 5% | Prevailing wage, DIR registration, certified payroll, payment/performance bonds |
| 7. Safety | 14% | Cal/OSHA IIPP, reporting serious injuries, fall protection, trenching, hazardous/unknown materials |
| 8. Practice | – | About 400 original questions weighted to the blueprint (this count is an assumption) and 3 full timed mock exams with Spanish/English toggle |

### 5c. Where to recruit a certified subject expert (revenue share, no upfront fee)

**Profile:**
- Bilingual (Spanish/English) holder of an active California licence, ideally a B (General Building).
- Better still: someone who already teaches Law & Business, in English or Spanish.
- Verify the licence on CSLB's public licence lookup before any agreement.

**Channels** (no one was contacted):
1. **LinkedIn search:** "licensed general contractor" + "California" + "Spanish/bilingual", plus construction-management instructors at California community colleges.
2. **Facebook groups** for Latino and Spanish-speaking contractors in California (search "contratistas California", "licencia de contratista"). These are also where the buyers are.
3. **Instructors of existing Spanish CSLB classes**, e.g. instructors who teach at schools such as Zack Academy's Spanish class. Independent instructors may welcome a royalty on an online product; approach them without poaching from their employer.
4. **Hispanic chambers of commerce and Latino builder/contractor associations** in Los Angeles, the Inland Empire and the Central Valley (to be searched; no specific organisation verified in this run).
5. **Reddit** (r/Contractor, r/Construction) and Udemy instructors of English CSLB Law & Business courses, for an English co-author later.

**Suggested terms:** 20–30% of net revenue plus named authorship. This is an **assumption**, not benchmarked.

---

## 6. Data gaps (not found or not verified)

- **CSLB:**
  - English Law & Business pass rate.
  - Whether "6,853" counts people or attempts.
  - Spanish share of all CSLB candidates.
  - Number of exam questions.
- **Search ads:** keyword volumes and CPCs for every exam, because Keyword Planner needs an Ads account.
- **App stores:** review counts and ratings for CSLB, Texas insurance and cosmetology prep apps. App Store pages were not opened.
- **Texas insurance:** full-year 2024, 2025 and 2026 Spanish volumes (only Jan–Aug 2024 was read).
- **Texas electrician:** whether the journeyman exam is offered in Spanish (sources conflict).
- **Cosmetology:** Texas Spanish-language share and pass rate; California 2024–2026 Spanish pass rates (the board publishes them in meeting packets, which were not read).
- **Volumes not found:**
  - ServSafe Manager: no volume or official pass rate.
  - ISA arborist: no volume or official pass rate.
  - Backflow tester: no volume or official pass rate.
  - CA notary: no volume or official pass rate.
  - PR perito electricista: no volume or official pass rate.
  - PR real estate: no volume or official pass rate.
- **Phlebotomy:** NHA figures come from a third-party page citing an NHA PDF that could not be opened.
- **Network:** WebFetch could not reach ca.gov, texas.gov or pearsonvue.com from this sandbox. Allowing those hosts would let later checks run without Firecrawl credits.
