# Audit checklist

Mark each: Confirmed / Likely / Hypothesis, plus where seen.

## 1. Crawl and index
- Site loads on HTTPS; one preferred version (www or not) redirects cleanly
- robots.txt does not block the site; sitemap exists, is declared, lists real URLs
- No stray noindex on pages that should rank
- Key pages are reachable from the menu within 3 clicks
- Content visible without running scripts (check with view-source or the script's word count)

## 2. On-page basics (per key page)
- One clear H1 matching the page's job; descriptive title and meta description
- Unique content, not copied from another page of the same site
- No leftovers from a template or another business (wrong business name, wrong specialty, wrong city)
- No server code, SQL or error text visible in the page source
- Images have meaningful alt text; pages are fast on a phone (test on a real mid-range phone)

## 3. Structured data
- Organisation or business schema present, matching visible facts
- Sector types used (see `../visibility-fix/references/schema-notes.md`)
- JSON-LD valid; no markup for things not visible on the page

## 4. AI access and answerability
- AI crawler rules match the client's decision (see `../search-visibility/references/ai-crawlers.md`)
- Key questions are answered in the first lines of a page, in plain words, with specifics (names, hours, fees, areas served)
- Author or doctor pages show real credentials; facts agree across pages
- The business is described the same way on its own site, profile and directories (entity consistency)

## 5. Local
- Business Profile claimed, categories right, hours right, phone matches site, photos recent
- Name, address, phone consistent across directories
- Reviews: count, recency, owner replies (do not buy or script reviews)
- Pages for areas served only where genuinely served

## 6. Trust
- Real people, address, registration or licence details where relevant, privacy policy, clear contact
- Claims follow the industry file's rules

## 7. Conversion path (see `visibility-sxo`)
- Phone is tap-to-call; booking button works on mobile; hours visible without scrolling
- One main action per page; form or call tracked as a conversion in analytics
