# Evidence labels

Every finding carries exactly one. Idea adapted from best-aeo-skill (MIT).

- **Confirmed**: directly observed (HTTP status, a missing tag in parsed HTML, invalid JSON-LD, a header). Say where.
- **Likely**: two or more observations agree, or one specific observation matches a known problem pattern.
- **Hypothesis**: judgment, a single weak signal, an emerging tactic, or something only the client can know. Needs human review before action.

When unsure, choose the weaker label. A tool score or a vendor statistic is at best Likely, and only if you can name the source.
