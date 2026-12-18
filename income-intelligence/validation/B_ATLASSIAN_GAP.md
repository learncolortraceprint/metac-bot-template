# Experiment B: Atlassian Cloud gap desk research

Date: 2026-12-18. Cost: $0 cash; 12 Firecrawl scrapes (the full budget) plus free web searches. Scored data: `validation/B_atlassian_gaps.csv` (20 rows).

## Bottom line

1. **No gap is open and unclaimed.** All 20 candidates already have Cloud apps. In the 8 Marketplace searches pulled through the public REST API, **54 of 196 unique listings had 3 or fewer installs and 0 reviews**. Many are near-copies aimed at the same high-vote tickets, often from vendors with several such apps:
   - Hullspark: 3 apps (0–4 installs)
   - RiverHub: 3 apps (0–1)
   - Aptify Tech: 3 apps (0–8)
   - Relay Studio, Great Work, Puzari Tech and Katabarwa Labs: 2 apps each (0–1)

   Picking a gap from the top-voted tickets is now an obvious, crowded strategy.
2. **These numbers argue against the plan's channel assumption** that "Marketplace search delivers installs". The listings with 0–3 installs got almost nothing from search. We do not know when they were listed, so some may simply be new (see data gaps).
3. **The prices that are visible fall below the plan's $1–5 per user per month.** The paid incumbent in the #2 gap, Appfire's Copy Space, charges $0.88 per user per month for users 1–100 and $0.55 for users 101–250. It is free for 10 users or fewer, and a 100-user annual licence is $880 ([pricing API](https://marketplace.atlassian.com/rest/2/addons/ac-copy-space/pricing/cloud/live)).
4. **Implication for the plan's week-3 kill rule.** Most gaps already have at least 4 apps rated 3.5★ or higher. The three below survive the rule or are borderline, but each has a weakness: low willingness to pay (#1), a hard build (#2) or heavy competition (#3). **Run the interviews before writing any code.** If fewer than 5 of 10 admins describe the #1 problem as recurring and costly, kill Experiment B.

## Method

- **Demand.** I queried Atlassian's public issue tracker through its anonymous REST API for the 100 most-voted unresolved Suggestions in CONFCLOUD (4,458 open) and JRACLOUD (5,972 open), plus 9 specific tickets.
  - [CONFCLOUD query](https://jira.atlassian.com/rest/api/2/search?jql=project%3DCONFCLOUD%20AND%20resolution%3DUnresolved%20AND%20type%3DSuggestion%20ORDER%20BY%20votes%20DESC&fields=summary,votes,created,status,watches&maxResults=100)
  - [JRACLOUD query](https://jira.atlassian.com/rest/api/2/search?jql=project%3DJRACLOUD%20AND%20resolution%3DUnresolved%20AND%20type%3DSuggestion%20ORDER%20BY%20votes%20DESC&fields=summary,votes,created,status,watches&maxResults=100)
  - Vote and watcher counts are as of 2026-12-18. The ticket status (Gathering Interest, Under Consideration, Future Consideration, In Progress) is the only signal of whether Atlassian may build the feature itself; no separate public roadmap entry was found for any candidate.
- **Shortlist.** I picked candidates a small Forge app could plausibly solve (reporting, cleanup, export, compliance, admin) and dropped core-UI requests that apps cannot change. I added community threads, Server/Data Center capabilities missing in Cloud (copy space, footnotes) and one 2026 platform change: the backup gap for Standard-plan sites.
- **Competition.**
  - Eight searches through the Marketplace REST API (`/rest/2/addons?text=…&hosting=cloud`) gave star rating, review count and `totalInstalls` per app.
  - For the other gaps I counted listings from web search only; their ratings are marked "not collected".
  - One pricing call covered Appfire Copy Space.
- **Scoring.** Each gap gets 1–5 on five criteria (5 = best for us), summed to a maximum of 25:
  - pain/frequency
  - willingness to pay
  - weakness of the competition
  - how simple it is to build on Forge
  - low risk that Atlassian builds it natively
- **Not done:** no logins, accounts, paywalls or contact with anyone. Firecrawl was used only for public JSON endpoints. My WebFetch tool could not reach `atlassian.com` hosts, so the only Atlassian pages read directly were Firecrawl scrapes; everything else comes from search snippets.

## Scored table (sorted by total)

| # | Gap | Votes (key ticket) | Cloud competition (★/reviews/installs) | Pain | WTP | Comp. weak | Build | Native risk (inv.) | Total |
|---|---|---|---|---|---|---|---|---|---|
| G02 | Confluence unused/oversized attachment cleanup | 297 ([CONFCLOUD-16577](https://jira.atlassian.com/browse/CONFCLOUD-16577), 2009) | ≥10 listings; best: Kupper 3.75/4/123, Easy Apps 0/0/73; 6+ listings at 0–4 installs | 3 | 2 | 3 | 4 | 4 | **16** |
| G01 | Copy an entire Confluence space | 882 ([CONFCLOUD-3191](https://jira.atlassian.com/browse/CONFCLOUD-3191), 2005) + 237 ([CONFCLOUD-14198](https://jira.atlassian.com/browse/CONFCLOUD-14198)) | Appfire 3.83/31/1,214 ($0.88/user/mo); 8 others at 1–168 installs | 4 | 3 | 3 | 2 | 3 | **15** |
| G03 | Jira access review per group/project (SOC 2) | 1,021 ([JRACLOUD-71967](https://jira.atlassian.com/browse/JRACLOUD-71967)) | ≥13 listings (ratings not collected) | 4 | 4 | 1 | 3 | 3 | **15** |
| G06 | Jira label management | 1,110 ([JRACLOUD-33672](https://jira.atlassian.com/browse/JRACLOUD-33672)) | ≥12; Advanced Label Manager 3.99/41/1,309 | 3 | 2 | 1 | 5 | 3 | 14 |
| G07 | Last comment column in Jira search | 800 ([JRACLOUD-2734](https://jira.atlassian.com/browse/JRACLOUD-2734), 2003) | ≥8; codefortynine 4.69/4/274; 6 listings at 0–5 installs | 3 | 1 | 2 | 5 | 3 | 14 |
| G08 | See/export all inline comments | 341 + 194 | See All Unresolved Comments 5.0/4/417; Comments Manager 4.27/12/170 | 3 | 2 | 2 | 4 | 3 | 14 |
| G09 | Incoming links macro | 629 ([CONFCLOUD-35218](https://jira.atlassian.com/browse/CONFCLOUD-35218)) | Appfire Linking 3.54/42/1,237; Lively 4.38/10/612; STAGIL 3.88/20/527 | 3 | 2 | 2 | 4 | 3 | 14 |
| G10 | Mandatory change comment on publish | 563 ([CONFCLOUD-6373](https://jira.atlassian.com/browse/CONFCLOUD-6373)) | 1 listing, 0 installs | 3 | 2 | 5 | 1 | 3 | 14 |
| G11 | Block closing while blockers are open | 517 ([JRACLOUD-43369](https://jira.atlassian.com/browse/JRACLOUD-43369)) | Free Workflow Building Blocks + ≥5 others | 3 | 1 | 2 | 5 | 3 | 14 |
| G12 | Sprint scope-change JQL/report | 1,493 + 1,321 | ≥10 listings | 4 | 3 | 1 | 3 | 3 | 14 |
| G14 | Page review dates / stale content | 52 ([CONFCLOUD-1675](https://jira.atlassian.com/browse/CONFCLOUD-1675)) | Midori Better Content Archiving + others; native Automation workaround | 3 | 3 | 2 | 4 | 2 | 14 |
| G19 | Cross-space task report/digest | 287 + 266 | Meetical (free) 5.0/2/345 | 3 | 2 | 3 | 4 | 2 | 14 |
| G20 | Personal-space governance | 948 ([CONFCLOUD-71300](https://jira.atlassian.com/browse/CONFCLOUD-71300)) | No dedicated app found | 2 | 2 | 4 | 4 | 2 | 14 |
| G04 | Confluence restricted-page/group access report | 126 ([CONFCLOUD-74405](https://jira.atlassian.com/browse/CONFCLOUD-74405)) | ≥8 listings + native export | 3 | 4 | 1 | 3 | 2 | 13 |
| G05 | Jira recycle bin | 726 ([JRACLOUD-36415](https://jira.atlassian.com/browse/JRACLOUD-36415), Under Consideration) | ≥17; Bloompeak 4.17/3/932; Sevidev 4.94/22/238 | 4 | 3 | 1 | 3 | 2 | 13 |
| G15 | Footnotes / migrated footnotes | 132 ([CONFCLOUD-68553](https://jira.atlassian.com/browse/CONFCLOUD-68553)) | Adaptavist Footnotes, Content Formatting Toolkit | 2 | 2 | 3 | 3 | 3 | 13 |
| G17 | Custom Jira notification email templates | 1,600 ([JRACLOUD-7266](https://jira.atlassian.com/browse/JRACLOUD-7266)) | Email This Issue 4.42/186/5,528 (adjacent) | 4 | 3 | 2 | 1 | 3 | 13 |
| G16 | Project backup for Standard plans | 1,031 ([JRACLOUD-34307](https://jira.atlassian.com/browse/JRACLOUD-34307)) | Rewind, Revyz, GitProtect, ProBackup and others | 4 | 4 | 1 | 1 | 2 | 12 |
| G18 | Custom PDF export | 204 ([CONFCLOUD-16733](https://jira.atlassian.com/browse/CONFCLOUD-16733)) | K15t, Midori exporters | 3 | 4 | 1 | 1 | 3 | 12 |
| G13 | Due-date reminders | 57 ([JRACLOUD-5474](https://jira.atlassian.com/browse/JRACLOUD-5474)) | Largely native now | 2 | 1 | 2 | 4 | 1 | 10 |

Full evidence, sources, complaints and the kill-rule check for each row are in the CSV.

**Checked and dropped:**
- [JRACLOUD-25493](https://jira.atlassian.com/browse/JRACLOUD-25493), the 1,000-issue export limit: resolved as Fixed (the cap is now 10,000).
- [JRACLOUD-70971](https://jira.atlassian.com/browse/JRACLOUD-70971), due-date notifications: closed as Duplicate.

## Top 3

1. **G02: Confluence storage cleanup (unused and oversized attachments)**, score 16. It has a real, dated pain: admins hit storage limits and cannot find the files using the space ([thread 1](https://community.atlassian.com/forums/Confluence-questions/Storage-exceeds-but-cannot-identify-which/qaq-p/2508798), [thread 2](https://community.atlassian.com/t5/Confluence-questions/Storage-went-20GB-over-our-limit-overnight-but-we-cannot-find/qaq-p/2516398), [thread 3](https://community.atlassian.com/forums/Confluence-questions/Storage-warning-demands-0-3-GB-deletion-but-only-217-MB-of/qaq-p/3239303)). No incumbent is strong: the best has 123 installs and 4 reviews. The build is a read-mostly scan of the REST API, and no Atlassian plan to build it was found.
   - **Weaknesses:** demand looks thin, since no app in the niche has more than 123 installs; use is episodic, so subscribers may cancel once cleaned up; and at least 6 copies with 0–4 installs already exist.
2. **G01: Copy an entire space**, score 15. It has the most votes of the candidates that are still open (882 + 237, open since 2005) and is a Data Center feature missing in Cloud. It also has the only proven paid demand found: Appfire has 1,214 installs with a middling 3.83★, and reviews report failed repeat copies and a stuck "[Copy in Progress]" label.
   - **Weaknesses:** the incumbent price is $0.88 per user per month or less, below target; the build is hard (large spaces, macros, attachments, permissions, Forge time limits); and Atlassian could port its Data Center feature.
3. **G03: Jira access review for SOC 2 / ISO**, score 15. It has the highest willingness to pay of the three (audit evidence), and [JRACLOUD-71967](https://jira.atlassian.com/browse/JRACLOUD-71967) has 1,021 votes.
   - **Weakness:** at least 13 listings already exist, so it would likely trip the plan's kill rule. It only makes sense as a narrower wedge, such as reviewer sign-off with evidence export for teams of 10–50 users, and their ratings were not collected.

**#1 is G02**, but it only beats G01 by one point. If the interviews show that agencies or PMOs copy template spaces **every month**, switch to G01, because that is recurring usage with proven paid demand.

## #1 minimal spec: "Storage Lens for Confluence" (MVP only)

**Job to be done:** "Our Confluence storage is over or near the limit. Show me exactly what uses it and let me safely remove what nobody uses."

**MVP features:**
1. **Admin page** (Forge `confluence:globalSettings` or a global page; visible to site and Confluence admins only).
2. **Scan job.**
   - Walk every space (or the spaces the admin picks) through the Confluence REST v2 API, queued with Forge async events and resumable in chunks.
   - Record each attachment's ID, file name, size, media type, container page, creator, created date and version count.
3. **Usage check.** An attachment counts as "unused" if no current page body links to it:
   - parse the storage format for `ri:attachment` / media references on its own container page and on pages that reference it across pages;
   - the MVP does not open historical versions.
4. **Report:**
   - storage by space;
   - the 100 largest files;
   - the unused list sorted by size, with total bytes recoverable;
   - "old versions" bytes for each attachment, if the API exposes version sizes (to verify).
5. **CSV export** of every table, which also serves as audit evidence.
6. **Safe cleanup:**
   - select unused attachments, run a dry-run summary, confirm, then move them to trash (no permanent delete);
   - write an action log (who, when, what, bytes) to Forge storage.
7. **No external egress.** Data stays in Forge storage, so the app can qualify for "Runs on Atlassian". Use only read/delete attachment, read page and read space scopes (exact scope names to verify).

**Out of MVP:** scheduled scans, a recurring digest email, retention rules, trash and page-version purge, Jira attachments, and multi-site support.

**Acceptance test:** on a test site seeded with known used and unused files, the scan classifies every file correctly, the CSV totals match the per-space attachment list in the UI, and nothing is deleted without confirmation.

**Pricing test:** free for 10 users or fewer. Test whether admins accept a paid tier at $1 per user per month. The only incumbent price found in this research is Appfire's $0.88, for a different product; competitor prices for G02 were not found.

## Where G02 users talk (for recruiting 8–10 interviewees; do not contact until the owner approves)

- [Confluence Cloud Admins group](https://community.atlassian.com/forums/Confluence-Cloud-Admins/gh-p/Confl_cloud) and its [discussion board](https://community.atlassian.com/forums/Confluence-Cloud-Admins/bd-p/Confl_cloudforum-board) on Atlassian Community. Its ["Introduce yourselves" thread](https://community.atlassian.com/t5/Confluence-Cloud-Admins/Introduce-yourselves-Confluence-admins/td-p/1663987) shows who the admins are.
- The Atlassian Community Confluence questions forum, specifically the people who posted storage threads (the three linked above, plus ["How do I find the largest attachments"](https://community.atlassian.com/forums/Confluence-questions/How-do-i-find-the-largest-attachments-in-my-Confluence-account/qaq-p/2505988) and ["Storage taken up by unknown documents"](https://community.atlassian.com/forums/Confluence-questions/Storage-Taken-up-by-unknown-documents/qaq-p/2519514)).
- [Jira Cloud Admins group](https://community.atlassian.com/forums/Jira-Cloud-Admins-discussions/Introduce-yourselves-admins/m-p/1606876) (many people administer both Jira and Confluence).
- Reddit: r/atlassian and r/jira (named in the plan), and r/sysadmin (IT admins who own Confluence). That r/confluence exists, or how active any of these are, was not confirmed.
- LinkedIn: no specific Confluence or Atlassian admin group was found. Fall back to searching people by title ("Confluence administrator", "Atlassian administrator", "Atlassian consultant").
- Atlassian Solution Partners and migration consultants, who run storage cleanups for clients: one consultant interview can cover several sites.

**Interview screen:** a Confluence Cloud admin on Standard or Premium who saw a storage warning, or spent time on cleanup, in the last 12 months. Ask about their current workaround, the hours it cost, whether they upgraded their plan or paid for anything, and how often it recurs. Do not pitch.

## Data gaps (not found / not collected)

- **Install and review numbers:**
  - The Marketplace field `totalInstalls` is used as reported; the API returned `totalUsers` = -1 (not disclosed).
  - Listing dates are not in the search API, so "0 installs" cannot be separated from "listed this week".
  - Install counts are a single snapshot with no trend.
- **Not collected (scrape budget used up):**
  - ratings and installs for the G03, G04, G11, G12, G14 to G19 competitors;
  - all prices except Appfire Copy Space;
  - the full 1–3★ review text for any app.
- **Atlassian roadmap:** checked only through ticket status on jira.atlassian.com. The public cloud roadmap page was not read, because WebFetch was blocked for atlassian.com hosts in this session.
- **Storage limits:** Confluence Cloud storage limits per plan were not verified, and they determine whether the G02 pain hits paying (Standard/Premium) customers or mainly Free sites.
- **Forge feasibility:**
  - G10: is there any hook that blocks publishing a page?
  - G02: Forge function time limits and storage quotas for large sites; whether attachment version sizes and trash items can be read through the API.
- **Backup change (G16):** the Backup Manager deprecation date (2026-03-30) comes from community posts only. CLOUD-12817 vote count: not found.
- **Unverified claim:** the native "disable personal spaces" setting (G20) comes from a community post and was not checked in Atlassian docs.
