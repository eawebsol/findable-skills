---
name: visibility-audit
description: Audits a website for search and AI visibility in one pass, covering crawl access, indexing, on-page basics, structured data, AI crawler rules, content answerability, local signals, trust and conversion path. Use when asked to audit a site, check how a site is positioned for SEO, AEO, GEO, AIO or SXO, find why a site is not showing up, or compare before and after.
license: MIT
---

# Visibility audit

Read `../search-visibility/SKILL.md` rules first. Output is a findings list with evidence labels, not a score.

## Steps
1. **Collect facts.** Run the fetch check on the homepage and 3 to 6 key pages (services, a doctor or advisor page, contact, a post):
   `python scripts/check_site.py <url1> <url2> ...`
   (Standard library only. It blocks private addresses. Add `--json` to save results.)
2. **Walk the checklist** in `references/checklist.md`. Use the script output for what it covers, and read the pages for the rest (content, trust, conversion).
3. **Compare against the claims ledger.** List every phone, hour, fee and name found on the site, the profile and printed material. Flag disagreements as findings.
4. **Check AI answers (optional, 15 minutes).** Use the question method in `../search-visibility/references/visibility-ladder.md`. Record the date and the tools used.
5. **Report.** Use `../visibility-report/templates/report.md`. Group by: Fix now (high, Confirmed), Next, Later, Needs the client. Each item: what, where, evidence label, why it matters in one sentence, who fixes it.

## Do not
- Score anything out of 100. Do not call the site "AI ready" or "optimised".
- Recommend llms.txt, FAQ schema or word-count targets as proven ranking tactics.
- Audit pages behind a login or fetch anything beyond the client's own domain without asking.
