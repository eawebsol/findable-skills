---
name: visibility-report
description: Produces client-ready visibility reports, monthly before and after comparisons, and a claims ledger that checks facts such as phone numbers, hours, fees and names agree across a website, business profile and printed material. Use when asked for a client report, progress update, monthly comparison, or to check consistency of business facts.
license: MIT
---

# Report

Read `../search-visibility/SKILL.md` rules first.

## Report (`templates/report.md`)
Plain language, short. Sections: what we checked and when; what is working; fix now; next; needs your decision; what we changed since last time. Every finding carries its evidence label. State clearly what cannot be measured. No promises.

## Monthly comparison
Save each audit as `reports/YYYY-MM-audit.md` and a JSON from the check script. Compare: findings fixed, new findings, AI-answer question results (same questions as last month), profile calls and direction requests, enquiries counted by the client. Say "no change" when that is true. Do not attribute results to work without evidence.

## Claims ledger (`templates/claims-ledger.csv`)
One row per fact a customer acts on: fact, true value, source of truth and owner, where it appears, what each place says, status (match, mismatch, missing), fixed on. Run it at onboarding, after any price, hours or staff change, and before ads go live. Mismatches are listed first in every report.

## Branding
Use the client's or agency's own branding as agreed. Add no third-party promotion.
