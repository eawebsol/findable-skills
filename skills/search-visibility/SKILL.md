---
name: search-visibility
description: Entry point for improving how a client's website is found, understood, cited and chosen across Google search, AI answer engines and AI assistants. Use when the user mentions SEO, AEO, GEO, AIO, SXO, AI Overviews, ChatGPT or Perplexity visibility, local search, Google Business Profile, a website audit, or "how is my site positioned". Detects the business type, sets up a client brief, then routes to the audit, fix, content, local, SXO and report skills.
license: MIT
---

# Search Visibility (router)

Goal: the client is found, trusted, recommended and chosen. Ranking is only one part.

## Terms (they overlap, so we organise by job, not acronym)
- **SEO**: be found in search engines. **AEO**: be the direct answer. **GEO**: be cited by AI tools.
- **AIO**: a consistent brand across AI ecosystems (some people use AIO for Google AI Overviews; ask if unclear).
- **SXO**: turn visitors into customers. Most checks serve several of these at once.

## First run for any client
1. Create `client/brief.md` from `references/client-brief-template.md`. Ask only for what is missing.
2. Detect the business type from the site and brief. Load the matching file in `references/industries/`. Regulated sectors (healthcare, finance, education claims) are a hard gate: read the file before writing any copy, schema or ad text.
3. Build the claims ledger (`../visibility-report/templates/claims-ledger.csv`): the 10 to 20 facts a customer acts on (phones, hours, fees, doctors or staff, prices, address). Source of truth is the client, not the website.
4. Run the audit, then pick the next skill.

## Routing
| Need | Skill |
|---|---|
| "Audit / how are we positioned" | `visibility-audit` |
| Add or fix schema, robots.txt, llms.txt, meta tags | `visibility-fix` |
| Write or restructure pages, doctor or author pages, FAQs | `visibility-content` |
| Maps, Google Business Profile, reviews, citations | `visibility-local` |
| Visitors leave, calls and bookings are low, wrong page type | `visibility-sxo` |
| Client report, monthly comparison, facts check | `visibility-report` |

Paid ads are out of scope here; hand off to the client's ads skill.

## Rules for every skill
1. Label every finding Confirmed, Likely or Hypothesis (`references/evidence-labels.md`). Never present a Hypothesis as a fix without saying a human must review it.
2. Never invent a number, ranking, traffic figure or "AI score". Say what was observed.
3. Never publish, edit a live site, or change a Business Profile without the client's explicit approval of that exact change.
4. Never promise rankings, citations or patient or customer numbers.
5. Rules and platform behaviour change. Where a reference says "last checked", re-verify before relying on it for advice that costs the client money.
6. Keep client deliverables free of our own promotion, except the client report's agreed branding.
7. Never store customer names, health details or contact lists in the workspace.

## References (load only when needed)
- `references/evidence-labels.md`: the three labels.
- `references/visibility-ladder.md`: retrieved, cited, mentioned, recommended.
- `references/ai-crawlers.md`: which bots to allow or block and why.
- `references/client-brief-template.md`
- `references/industries/`: `healthcare-india.md`, `professional-services.md`, `education.md`, `general.md`
