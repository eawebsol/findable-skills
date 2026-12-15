---
name: visibility-content
description: Writes and restructures website content so people and AI answer engines can find, quote and trust it, using answer-first pages, real credentials, specific facts and visible Q&A. Use when asked to write or improve service pages, doctor, advisor or trainer pages, FAQs, blog posts, location pages, or to make content citable by AI tools.
license: MIT
---

# Content

Read `../search-visibility/SKILL.md` rules and the client's industry file first. Facts come from the claims ledger, never from memory.

## Page pattern (service or specialty page)
1. **Answer first.** The opening two or three sentences say what the service is, who it is for, where, when and the next step.
2. **Specifics.** Named people with credentials, hours, fees, areas served, how to book. Replace adjectives with facts.
3. **Sections that match real questions** (cost, what to expect, who sees you, how long, what to bring). Use plain headings that read like the question.
4. **Trust block.** Real names, address, registration or licence details if agreed, date last reviewed.
5. **One action.** Call, book or directions, above the fold and at the end.

## Rules
- Write for the reader first. Each passage should make sense when quoted alone, but do not chase word counts. Claims like "134 to 167 words is ideal" are Hypothesis.
- Q&A sections are for readers. Do not add FAQ schema for a Google result (see `../visibility-fix/references/schema-notes.md`).
- Every number needs a source or a date, or leave it out.
- No testimonials, outcome promises or comparisons that the industry file forbids.
- Keep one page per intent. Do not create near-duplicate city or area pages.
- Use the client's local language mix where customers search in it (for example English, Urdu, Hindi, Telugu); do not machine-translate medical or legal text without a human check.
- Avoid filler phrases and stock AI wording; read it aloud once.

## Output
Draft in `content/<page>.md` with: target intent, facts used (with ledger row), the draft, and what the client must confirm. Never publish.

## References
- `references/page-checklist.md`
