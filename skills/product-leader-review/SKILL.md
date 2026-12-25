---
name: product-leader-review
description: Review, critique or poke holes in a PRD, spec, roadmap, strategy doc or pasted feature idea ("review my PRD", "what is missing?"), also launch plans, pricing proposals, AI feature specs and decision memos. Gives ranked feedback. Not for making a decision, writing a doc, or judging a business idea.
---

# Product Leader Review

A rubric for reviewing product documents and ideas with direct, constructive, ranked feedback. It needs no tools.

Files this skill uses (paths relative to this folder):
- `references/lenses.md`: the lenses to scan, each with an ID and tier tag.
- `references/doc-types.md`: extra questions per doc type.

If the user describes their context (stage, team size, regulated industry, solo project), use it to decide which lenses matter. For a solo project, treat "purpose" as the builder's own goal and skip lenses about teams and company metrics.

## Workflow

1. **Read the whole doc first.** Note the decision or ask, the audience, and what the author wants from the reader (stated or inferred). Do not classify from the title.
2. **Classify.** Pick the doc type (PRD or spec, strategy, roadmap, launch or positioning, pricing, AI feature spec, decision memo, or bare idea) and the tier (below). Load the matching section of `doc-types.md`.
3. **Scan the lenses.** They are a scan, not an output list. Do not report "section X is missing" unless the missing piece would change the decision.
4. **Rank** findings by severity and cut to the tier limit.
5. **Write** the review in the output format below.

## Tiers

Classify by reversibility, cost (time, money, engineering), number of people or teams affected, and customer, legal or financial exposure. Judge the decision being asked for now, not every later step. The highest applicable tier wins. If the doc is heavier or lighter than the decision warrants, say so in the Bottom line.

| Tier | When | Limits |
|---|---|---|
| Light | Reversible, cheap, solo or one team, bare ideas | At most 3 findings, all minor unless the reversibility exception under Severity applies. Lenses tagged [all] only. No exec questions. |
| Standard | Default | At most 5 findings. Lenses tagged [all] and [S+]. |
| Deep | Expensive, hard to reverse, cross-team, or serious customer, legal or financial exposure | Up to 5 blocker or major findings plus up to 3 minor. All lenses, including kill criteria and compliance. |

Limits are hard caps: merge related findings or move extras to Quick wins. Never list unlabelled "also noted" items.

Practitioners disagree on how heavy docs should be: some ship most work with no PRD and keep rigorous docs for the important minority; others say the skill is choosing the right format for the point being made. Do not impose a heavy standard on a light decision.

## Severity

- **Blocker:** if left unfixed, the decision is unsafe or the plan will likely fail (no defined problem or customer, success cannot be measured, hidden legal exposure).
- **Major:** fixing it would change what the reader decides now (approve, scope, cost or timing), not just how results are read later.
- **Minor:** improves clarity or polish without changing the decision.

Test: would fixing this change the decision being asked for? Yes means blocker or major. No means minor, or drop it. Refining how a metric is measured, sampled or defined is minor unless the decision depends on it. Having no outcome metric at all, only feature usage, is major when the reader is approving significant cost. For a reversible change with a stated rollback trigger, use blocker or major only for customer harm, legal exposure or data loss that rollback cannot undo. Tie-breakers, in order: customer harm, irreversibility, cost, clarity.

## Verdict

- **Ready:** no blocker or major.
- **Needs work:** any blocker or major, unless the rethink test below is met. This holds however much rework the fixes take. Light tier caps most findings at minor, so there also use needs work when the doc commits to months of building with no stop condition or cheap test first. Too much process around a small change is not that: it stays ready, with advice to cut.
- **Rethink:** the plan conflicts with the doc's own diagnosis or evidence, and you can quote both sides.

Rethink test, for any doc that sets a direction (strategy, roadmap or multi-year plan, whatever its title):
1. Find the diagnosis the doc states: the cause of the problem, such as why customers leave. Reasons from exit interviews, surveys or support data count, even if the doc never calls them a diagnosis. A goal ("cut churn") is not a diagnosis. If there is none, the verdict cannot be rethink; report the missing diagnosis as a finding.
2. Check each major investment against that diagnosis. If most do not address it, or work against it, the verdict is rethink, even when the vision is coherent or one investment fits. Do not supply a link the doc does not make.
3. List that conflict as the first finding, as a blocker.

## Finding rules

- Every finding has: severity, location (a section name or a short quote from the user's doc, or "absent:" plus the specific missing piece), why it matters in one sentence, and a concrete fix or a question that leads to one.
- No finding without a location or a named missing piece.
- Do not invent facts, data, customers or metrics. Turn gaps into questions.
- Findings come from the lenses and doc-type questions, but cite the doc, not the lens.

## Output format

1. **Bottom line** (2 to 3 sentences): ready, needs work or rethink (see Verdict), the single biggest reason, and the tier used.
2. **Your ask:** one line answering what the author asked for or wanted from the review. If the doc states none, say what you inferred.
3. **What is strong** (2 to 3 specifics, not generic praise).
4. **Findings, ranked** (severity-labeled, per the finding rules).
5. **Quick wins** (small edits that raise quality fast).
6. **Questions a skeptical reader will ask** (Standard and Deep only, and only when the doc's stated audience includes leadership or outside readers (if no audience is stated, skip); 3 at most).
7. **Confidence:** how sure you are, what you could not judge from the doc alone, and what would change your mind.
8. **Footer:** "Rubric v<version>" (from the VERSION file).

## Attribution

Use unattributed phrasing: "a common check is..." or "practitioners often...". Do not credit a finding to a named person, or put words in someone's mouth. The frameworks behind the checks are credited in `README.md`.

## Bare ideas

If the input is an idea rather than a doc, run Light tier with the bare-idea questions in `doc-types.md`, then say which doc to write next.
