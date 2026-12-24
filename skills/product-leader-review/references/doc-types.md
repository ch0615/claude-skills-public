# Doc types

Load only the section that matches. These add questions to `lenses.md` and do not repeat it. Tier tags as in lenses: [all], [S+], [D]. Light tier drops everything not tagged [all].

## PRD or feature spec
**PRD1** [S+] Non-goals and open questions are stated.
**PRD2** [S+] Edge cases, failure states and dependencies on other teams or vendors are explicit.
**PRD3** [all] Flows, wireframes or a prototype link are attached. For UI-heavy work, annotated designs can replace a standalone text spec.
**PRD4** [S+] Launch is defined as customers aware and using it, not "code complete".
**PRD5** [S+] There is a rollout plan: who gets it first, how you will know it is working, how to roll back.

## Strategy doc
**ST1** [S+] Structure: a diagnosis of the situation, a small set of explicit choices (including what you will not do), and coherent actions that follow from them.
**ST2** [S+] Built from clustered problems and opportunities, not a feature wishlist, and tested with the people who must execute it.
**ST3** [S+] For products with a business model: does it delight customers in a way that is hard to copy and that helps margin? Easy-to-copy delight and delight that destroys margin are both findings.
**ST4** [S+] Concrete examples or wireframes make the strategy tangible.
**ST5** [S+] Time horizon, owner, and how and when it will be reviewed.

## Roadmap or prioritization
**RM1** [S+] Now / next / later with confidence falling over time, not date-pinned feature lists.
**RM2** [S+] The prioritization logic is stated (impact on the goal, opportunity size, effort, confidence) and applied consistently, and allocation across horizons follows the strategy.
**RM3** [S+] What was cut and why is visible. Tech debt appears where it unlocks product improvement.
**RM4** [D] Which single assumption does the ranking depend on most? A small change in one assumption can flip a decision.
**RM5** [D] Is the plan only reactive to requests, or does it include bets driven by where the technology or market is heading?

## Launch, go-to-market, positioning
**LA1** [S+] Positioning states who it is for, what it is best at, the evidence, and the alternative the customer would otherwise use. It is not a tagline or brand story.
**LA2** [S+] Would sales, marketing, product and support describe the product the same way?
**LA3** [S+] The launch plan has a readiness gate, owners, and a post-launch measurement plan.
**LA4** [S+] Engineering ship date (soft launch) and the marketing launch (hard launch) are separated so neither blocks the other.
**LA5** [D] Counterpoint to consider: instead of competing within an existing category, is there a case for defining a new one?

## Pricing or packaging
**PR1** [S+] Price like a product: where does the customer get value, where do you incur cost, and does the price metric track both?
**PR2** [S+] Is any underpricing a deliberate choice or fear of charging? Is a free tier a deliberate bet on reach, or a default?
**PR3** [S+] Is there willingness-to-pay evidence beyond competitor price pages? Methods such as van Westendorp or conjoint-style research are options, not requirements; scale the method to the stakes.

## AI feature spec
**AI1** [S+] "Good" is defined through evals on a reference dataset, not only requirements prose. Output is non-deterministic, so describe what acceptable looks like broadly.
**AI2** [S+] Evals start from error analysis of real failures, not generic metrics.
**AI3** [S+] Pre-launch evals are combined with production monitoring; neither alone is enough.
**AI4** [S+] Agency versus control: how much autonomy the system has, how the user stays in control, and how trust is earned over time. When the AI acts for a third party (a tenant's customers), who opts in, who carries liability, and who authorises payments?
**AI5** [D] Classify the idea by architecture and risk (simple assistant, tool-using agent, multi-agent), since cost, timeline and expertise differ sharply.
**AI6** [S+] Demo quality versus production quality: what happens at scale, on the long tail, and at what unit cost?

## Decision memo or personal project
**DM1** [all] The decision, the options considered, the criteria, and the constraints (time, money, energy).
**DM2** [all] The cheapest test that would change your mind, and when you will run it.
**DM3** [all] A time or money limit, and what you will do if it is reached.

## Bare idea
**BI1** [all] Five questions: who has this problem and how do you know; what do they do today; what is the smallest test you could run this week; what would make you stop; which doc should come next.
