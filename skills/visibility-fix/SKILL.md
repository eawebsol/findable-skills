---
name: visibility-fix
description: Implements technical and markup fixes for search and AI visibility, including JSON-LD schema for clinics, businesses and people, robots.txt and AI crawler rules, sitemaps, meta tags, canonical tags, and optional llms.txt. Use after an audit, or when asked to add schema, fix robots.txt, write meta descriptions, or prepare WordPress or Elementor changes.
license: MIT
---

# Fix

Read `../search-visibility/SKILL.md` rules first. Prepare changes as files or snippets in `fixes/`. Do not edit a live site until the client approves that exact change.

## Workflow
1. Take the next Confirmed or Likely finding from the audit. Skip Hypotheses unless the client agrees.
2. Prepare the smallest change that fixes it. Show the before and after.
3. For schema: put facts in a JSON file and generate, never hand-write:
   `python scripts/make_clinic_schema.py examples/sample-clinic.json > fixes/schema.json`
   Use only facts that are visible on the page. Validate at validator.schema.org.
4. Give installation steps for the client's platform (`references/wordpress-elementor.md`).
5. After the client applies it, re-run the audit check for that page and record the result.

## References
- `references/schema-notes.md`: which types to use, what to avoid, "last checked" notes.
- `references/robots-and-llms.md`: robots.txt, sitemap, llms.txt guidance.
- `references/wordpress-elementor.md`: where each change goes.
- `templates/`: JSON-LD starting points for Person and Course.
