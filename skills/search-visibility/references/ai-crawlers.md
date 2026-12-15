# AI crawlers (last checked 2026-12-15; confirm against each vendor's docs)

Three kinds: training crawlers, search crawlers, and user-triggered fetchers. Blocking training does not have to mean blocking search.

| Token | Purpose |
|---|---|
| GPTBot | OpenAI training |
| OAI-SearchBot | ChatGPT search results |
| ChatGPT-User | Fetch when a user asks |
| ClaudeBot | Anthropic training |
| Claude-SearchBot | Claude search |
| Claude-User | Fetch when a user asks |
| PerplexityBot / Perplexity-User | Perplexity search / user fetch |
| Google-Extended | Control token for Gemini use; does not affect Google Search ranking |
| Applebot-Extended | Control token for Apple AI use |
| CCBot, Bytespider, Amazonbot, Meta-ExternalAgent, cohere-ai | Other crawlers |

## Default advice for a local business that wants to be found
Allow search and user-triggered bots. Training is the client's choice; ask. Do not block `*` by accident (common with staging rules left on). A CDN or firewall can block bots even when robots.txt allows them: that is Hypothesis until server logs or a test fetch confirm it.
