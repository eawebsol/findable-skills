# findable-skills

Agent skills that help a web or marketing agency improve how a client's website is found, understood, cited and chosen: SEO, AEO, GEO, AIO and SXO in one kit. Works with any agent that reads `SKILL.md` folders (tested design for Claude Code and Google Antigravity; see "Status").

## Why seven skills
SEO, AEO, GEO and AIO share most of their checks, so the kit is organised by the job to be done, not by acronym.

| Skill | Job |
|---|---|
| `search-visibility` | Router. Client brief, industry rules, evidence labels, claims ledger |
| `visibility-audit` | One-pass audit with a fetch script (standard library only) |
| `visibility-fix` | Schema generator for clinics and doctors, robots.txt, meta, WordPress notes |
| `visibility-content` | Answer-first pages, credentials, facts |
| `visibility-local` | Business Profile, citations, reviews |
| `visibility-sxo` | Page type match, conversion path, persona checks |
| `visibility-report` | Client report, monthly comparison, facts check |

## Install
Read `install.sh` first, then:
```
./install.sh --claude            # or --claude --project
./install.sh --antigravity       # or --antigravity --project
./install.sh --dest /my/skills
```
Or copy the folders in `skills/` into your agent's skills folder by hand. Keep them together.

## Use
- "Audit https://client.example and tell me how it is positioned."
- "Prepare schema for this clinic from these facts."
- "Check whether the phone numbers and hours agree everywhere."
- "Why do visitors not call? Check the mobile path."

## Principles
1. Every finding is labelled Confirmed, Likely or Hypothesis.
2. No invented scores, traffic or ranking promises.
3. Nothing goes live without the client's approval of the exact change.
4. Regulated industries load their rules before any copy is written.
5. Facts that customers act on live in one claims ledger and must match everywhere.

## Tests
`python3 tests/validate_skills.py` and `python3 -m unittest discover -s tests -p "test_*.py"`

## Credits
Ideas and structure adapted, with thanks, from these MIT-licensed projects. No code was copied.
- AgriciDaniel/claude-seo: router with sub-skills, SXO page-type mismatch idea, drift comparison idea
- zubair-trabzada/geo-seo-claude: client reports, AI crawler checks, monthly comparison idea
- metawhisp/best-aeo-skill: evidence labels, audit and fix split
- coreyhaines31/marketingskills: AI visibility ladder, facts consistency check, description style

## Status and limits
- Version 0.1. The audit script reads public pages only and does not render JavaScript.
- Rules and platform behaviour change; references carry "last checked" dates.
- Industry files are starting points, not legal advice.
- Not yet run inside Antigravity or Claude Code by the author of this kit. Folder locations for each agent can change; check their docs.
