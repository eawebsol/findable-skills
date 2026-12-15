# WordPress and Elementor notes

- Titles and meta descriptions: the SEO plugin's page settings (Yoast, Rank Math or similar), not the theme.
- JSON-LD: a custom code snippet plugin or the SEO plugin's schema feature, site-wide for the business, per page for people and courses. Avoid two plugins both printing schema for the same thing (duplicates).
- Elementor: use real Heading widgets for H1 and H2, not styled text. Add alt text in the Media Library. Make phone numbers Link widgets with `tel:`.
- Buttons that open nothing (`#`) are a frequent defect; test every button on a phone.
- Always test on a staging copy first and keep a backup before changes.
- Redirects when changing URLs: 301, one hop.
