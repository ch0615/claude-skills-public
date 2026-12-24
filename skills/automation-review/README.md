# automation-review

A Claude Code skill that reviews every scheduled task, cron job, or launchd agent BEFORE you
create it — so you never end up running a full LLM agent session for a one-line deterministic
command.

## The 3-sentence hook

A 16GB Mac once thrashed into a full out-of-memory livelock — over a hundred leftover Claude
agent sessions, each loading dozens of MCP servers, never exited and ate all the RAM; only a
reboot fixed it. The root cause: two scheduled "routines" fired every 20-30 minutes and each
spawned a brand-new agent session just to run a tiny deterministic script. This skill is the
fix, packaged as a reusable pre-flight: it forces you to ask "does this really need an LLM?"
before wiring up any recurring job, and gives you the lightweight patterns (launchd/cron +
small scripts) to use instead.

## What it does

- Walks a decision tree — cloud routine → launchd/cron → agent-based scheduled task, lightest
  first — for every new or changed automation.
- Caps how often an agent runtime is allowed to fire (never sub-hourly; a few times a day at
  most) and keeps the whole "fleet" small enough that a watchdog can absorb a mistake.
- Ships the "de-agent" pattern: move the one deterministic step in an agent routine (relay,
  parse, format) into a small script, and run the whole thing on launchd/cron instead.
- Documents the macOS launchd gotchas that cost the most debugging time (Full Disk Access,
  cloud-synced log paths, bare PATH, verifying a job actually exits).
- Gives you a watchdog/reaper concept as a backstop — not a substitute for keeping the fleet
  small in the first place.

## Install

Drop the whole `automation-review/` folder into either:

- `~/.claude/skills/automation-review/` — available in every project on this machine, or
- `<your-project>/.claude/skills/automation-review/` — scoped to one project.

Claude Code discovers skills by folder + `SKILL.md` frontmatter automatically; no registration
step needed. Try it by asking Claude something like "set up a job that checks X every 20
minutes" — it should load this skill and walk you through the decision tree before creating
anything.

## Make it binding (recommended)

Skills only activate when Claude decides they're relevant. If you want this review to be
**mandatory** rather than best-effort, add a line like this to your `CLAUDE.md`:

```markdown
> **Mandatory pre-flight — automation:** Before creating or modifying ANY background
> automation (a scheduled task/routine, a cron job, or a launchd agent), or diagnosing
> Mac RAM/slowness, you MUST first load and apply `automation-review/SKILL.md`. It chooses
> the lightest correct runtime and prevents agent-session leaks. Do not skip it.
```

Place it near the top of `CLAUDE.md`, alongside whatever other "always do this first" rules
you keep.

## Optional hardening: enforce it with a hook

A `CLAUDE.md` instruction is a strong nudge but not a guarantee — Claude could still create a
scheduled task without reading the skill first. If you want a hard guarantee, Claude Code
supports a `PreToolUse` hook in `settings.json` that can intercept the specific tool calls that
create scheduled tasks/routines and block or redirect them until the review has run. This
README won't walk through an implementation (hooks are project-specific and depend on which
tool names you're gating), but if you want deterministic enforcement instead of relying on the
model reading `CLAUDE.md`, that's the mechanism to reach for.

## What you'll need on macOS

The launchd playbook in `SKILL.md` and the `templates/launchd_job.plist` template assume
**Full Disk Access (FDA)** is granted to whatever process actually reads your files — typically
`/bin/bash`, not `python3` or `node` directly. This matters most if your scripts or data live in
a cloud-synced folder (iCloud Drive, Dropbox, Google Drive): without FDA on the right binary,
launchd jobs that touch those paths fail with "Operation not permitted," and logging to a
cloud-synced path fails outright (exit 78, empty log — logs must be local). Grant FDA once via
System Settings → Privacy & Security → Full Disk Access, add your shell/launcher, and keep log
paths under your local `Library/Logs` folder. This is a broad grant: scripts run through that shell
can read far more of your disk. If you'd rather not, keep the job's files out of cloud-synced folders.

If you're not on macOS, the launchd-specific mechanics don't apply, but the underlying
principles do: run scheduled jobs through whatever your OS's lightweight scheduler is (cron,
systemd timers, Task Scheduler), keep logs local, pin your PATH/environment explicitly, and
always verify a job actually exits rather than just checking that it "ran."

## Files

```
automation-review/
├── SKILL.md                        ← the skill itself (read this first)
├── README.md                       ← you are here
└── templates/
    ├── launchd_job.plist           ← annotated launch-agent template
    ├── review_checklist.md         ← pre-flight checklist to run before shipping any job
    └── imessage_relay_wrapper.py   ← deterministic de-agent pattern (poll → relay via API)
```
