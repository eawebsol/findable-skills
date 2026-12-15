# robots.txt, sitemap, llms.txt

- Keep it simple. Allow normal crawling; list the sitemap. Do not block CSS or JS.
- AI bots: decide with the client (`../../search-visibility/references/ai-crawlers.md`). Write one `User-agent` group per bot you restrict.
- Never ship staging rules (`Disallow: /`) to the live site; this is the commonest disaster.
- Sitemap: only real, indexable URLs; update on publish. WordPress SEO plugins generate it.
- **llms.txt** is an informal proposal. We found no confirmed evidence that search engines or AI tools reliably use it. Treat as optional, low priority (Hypothesis). If a client wants one, keep it short: name, what you do, key pages, contact, with facts matching the site.
