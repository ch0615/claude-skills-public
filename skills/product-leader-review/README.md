# product-leader-review

A Claude Code skill that reviews a PRD, spec, strategy doc, roadmap, launch plan, pricing
proposal, AI feature spec or decision memo the way a demanding product leader would: a verdict
first, then a few ranked findings, each tied to a specific place in your doc.

## Why it's different from "review my PRD"

Ask an assistant for feedback and you usually get twenty equal-weight comments. This rubric makes
it choose:

- **Rigor matches the decision.** A small reversible change gets at most three findings. An
  expensive, hard-to-reverse bet gets the full set, including kill criteria and compliance.
- **Hard caps on findings**, so the important ones aren't buried.
- **One severity test:** would fixing this change the decision being asked for? If not, it's minor
  or it's dropped.
- **Every finding cites your doc** or names the specific missing piece. Gaps become questions, not
  invented facts.
- **It checks your numbers** and flags the ones that don't reconcile.

## Install

```bash
mkdir -p ~/.claude/skills && cp -R skills/product-leader-review ~/.claude/skills/
```

Then ask for "review my PRD", "poke holes in this roadmap", or paste a rough idea.

## Files

```
product-leader-review/
├── SKILL.md                  ← workflow, tiers, severity test, output format
├── VERSION                   ← rubric version, printed at the end of each review
└── references/
    ├── lenses.md             ← the checks, each with an ID and a tier
    └── doc-types.md          ← extra questions per kind of doc
```

Treat the checks as prompts for a better conversation, not as rules.

## Credits

Many checks are my short paraphrase of ideas other people developed. Go to them for the real thing:

| Checks | Idea | From |
|---|---|---|
| E1 | Four product risks: value, usability, feasibility, viability | Marty Cagan |
| ST1 | Diagnosis, guiding policy, coherent actions | Richard Rumelt |
| ST3 | DHM: delight, hard to copy, margin-enhancing | Gibson Biddle |
| S1 | Product strategy stack | Ravi Mehta |
| S2 | Where to play, how to win | A.G. Lafley and Roger Martin |
| E3 | Continuous discovery | Teresa Torres |
| LA1 | Positioning against the customer's real alternatives | April Dunford |
| RM1 | Now / next / later roadmap | Janna Bastow |
| D2 | Situation, complication, resolution | Barbara Minto |
| AI2 | Error analysis before eval metrics | Hamel Husain and Shreya Shankar |

None of them reviewed or endorsed this skill. The rest is common practice and my own judgment.
