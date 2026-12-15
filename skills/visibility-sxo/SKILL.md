---
name: visibility-sxo
description: Diagnoses why visitors do not become customers, checking that each page type matches what searchers want, that the conversion path works on mobile, and that trust and clarity hold for each kind of visitor. Use when traffic exists but calls, bookings or form fills are low, when a page ranks poorly despite good basics, or when asked for SXO, search experience, conversion or wireframe help.
license: MIT
---

# SXO

Adapted from the ideas in claude-seo's SXO skill (MIT): a technically clean page can still fail if it is the wrong kind of page or hard to act on.

## Steps
1. **Pick the page and its main query.** Ask the client what action they want (call, book, directions, form).
2. **Look at what ranks.** Search the query, note the page type of the top results (see `references/page-types.md`) and any local pack, People Also Ask or AI answer. Record the date.
3. **Compare page type.** If the results are mostly one type (for example "doctor near me" shows maps and clinic pages) and the client's page is another type, flag a mismatch (Likely).
4. **Walk the conversion path on a phone**: land, understand in 10 seconds, trust, act. Note every point where it breaks (button goes nowhere, number not tappable, hours hidden, form too long).
5. **Score personas, not pages.** Define 3 to 5 visitors (for example parent of a sick child at 6 pm, elderly patient's family member, someone comparing tests). For each, rate Relevance, Clarity, Trust, Action as High, Medium or Low with a one-line reason. No fake numeric scores.
6. **Propose a wireframe in words** for the weakest page: what appears first, second, third, with the real text, not "add a CTA".
7. **Measure**: confirm calls, bookings and form submits are tracked as conversions, counted on success, not on click. Without this, nothing above can be judged.

Hand off: content gaps to `visibility-content`, markup to `visibility-fix`, listing gaps to `visibility-local`.
