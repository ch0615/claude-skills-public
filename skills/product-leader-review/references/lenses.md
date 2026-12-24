# Lenses

Scan these; do not list them. Tier tags: [all] every tier, [S+] Standard and Deep, [D] Deep only.

## Weight
**K1** [all] Is the rigor of the doc proportional to the decision? A heavy doc for a small reversible tweak, or a thin doc for an expensive, hard-to-reverse bet, is itself a finding.

**K2** [all] Do the doc's numbers and statements reconcile? Recompute derived figures (averages, uplift, timelines, targets against the addressable base) and flag internal contradictions; check whether small counts can show the claimed change.

## Problem and customer
**P1** [all] Is there a crisp problem statement for a specific customer, separate from the proposed solution? Needs (what people want) and problems (what blocks them) are not conflated.
**P2** [all] Is the job the customer is trying to get done stated plainly, along with what they do today?
**P3** [S+] Is the evidence for the problem real (interviews, usage data, support signals, firsthand observation) or asserted?
**P4** [D] Does the doc show research changing the team's understanding, rather than backing a solution already chosen?

## Strategy fit
**S1** [S+] Does it ladder up: purpose, strategy, roadmap, goals? Define top-down, debug bottom-up: missed goals point to the roadmap; a wrong roadmap points to the strategy. For solo projects, "purpose" is your own goal for the project.
**S2** [S+] Is there a real choice (where to play, how to win, what you will not do) under limited resources? If the doc could be anyone's roadmap, flag it.

## Decision clarity
**D1** [all] Is the decision or ask at the top? Can a busy reader tell in 30 seconds what is being requested?
**D2** [S+] Does the narrative run situation, complication, resolution?
**D3** [S+] Are tradeoffs visible: what is cut or deprioritized, framed against the goals of the whole (company or project), not only the team? Is the strongest opposing view addressed?
**D4** [all] Who decides, who is consulted, by when, and what does the author want from reviewers (approval, challenge, resources)?

## Metrics
**M1** [all] Is success a customer or business outcome, not just feature usage?
**M2** [S+] Is there one primary metric, as an absolute count with an explicit time frame? Ratios and averages belong as secondary or guardrail metrics, since a ratio can rise while the underlying base shrinks.
**M3** [S+] Do guardrail metrics catch how the primary could be gamed or cause harm (quality, retention, revenue, trust)?
**M4** [S+] Is each metric defined precisely enough that a data person could write the query tomorrow?
**M5** [D] Do metrics nest (company, area, team) so the team metric moves the one above it?
**M6** [D] Where scale matters, is a volume or growth metric paired with an efficiency or cost metric? Ratios are fine here.

## Evidence and risk
**E1** [S+] Are the riskiest assumptions named (will they want it, will it work for the business, can we build it, can they use it), and is validation matched to the risk: existing data, conversations, tests, experiments, staged release?
**E2** [S+] Warning signs of low evidence: a tidy roadmap with no experiments, nothing learned from past work, a team that seems disengaged from the plan.
**E3** [D] Is discovery continuous and tied to a desired outcome, not a one-off?
**R1** [D; also S+ when hard to reverse] Are there pre-committed kill criteria: signals that would make you pivot or stop, agreed before launch, with a named decider?

## Scope and sequencing
**Q1** [all] Is there a smallest version that tests the core bet?
**Q2** [S+] Is the sequencing explained: why this before that?

## Feasibility, constraints, alternatives
**F1** [S+] Are effort, dependencies and feasibility risk stated, including who must build or approve what?
**C1** [S+] Are legal, regulatory, privacy, security or platform-policy implications identified? In regulated domains, is there a named owner? ([D] for regulated domains.)
**U1** [S+] Where users are touched: key flows, failure states, accessibility, and support burden.
**A1** [S+] What do customers do today, and what do competitors or substitutes offer? Why does this win?
