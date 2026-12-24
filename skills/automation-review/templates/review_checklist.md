# Automation Pre-Flight Checklist

Run through this before shipping ANY new or changed recurring automation (cron, launchd,
agent-based scheduled task, Cowork task). Copy into the conversation and check each box.

## 1. Classify — does each run need an LLM?
- [ ] I walked the Core Decision tree (in `automation-review/SKILL.md`).
- [ ] Deterministic (fixed command, no NL judgment)? → launchd/cron, **not** an agent routine.
- [ ] One small NL step around a deterministic core? → de-agent the step, run on launchd/cron.
- [ ] Truly reasons over open-ended input every run? → an agent-based routine may be justified.
- [ ] Data lives in the cloud / doesn't need the local machine? → prefer a **cloud routine**.

## 2. Runtime chosen = lightest that works
- [ ] Preference order respected: cloud → launchd/cron → agent-based routine.
- [ ] If an agent/LLM routine: it is justified in writing AND fires **≤ a few times/day**
      (NEVER sub-hourly on an agent runtime).
- [ ] Combined agent-routine fleet still well under ~10 fires/day.

## 3. If launchd — gotchas applied
- [ ] If scripts or data are cloud-synced: entry point is `/bin/bash` (NOT `/usr/bin/python3` /
      `node` directly).
- [ ] Any cloud-synced script (iCloud/Dropbox/Drive) is reached via bash; the interpreter
      child inherits the shell's file-access permissions.
- [ ] Log paths are **local** and written in full (`/Users/<you>/Library/Logs/...`; launchd does
      not expand `~`), never cloud-synced.
- [ ] PATH is pinned (node/python/git), in `EnvironmentVariables` or the bash launcher.
- [ ] Schedule set via `StartCalendarInterval` / `StartInterval`.

## 4. If de-agenting a notification/relay step
- [ ] Deterministic wrapper written (parse output → send via API/CLI; see
      `imessage_relay_wrapper.py`).
- [ ] Recipient read from config at runtime; sends nothing if unset or on script error.

## 5. Verify (lifecycle, not just output)
- [ ] Test-run: `LastExitStatus = 0`.
- [ ] **No lingering process** after the run (the whole point).
- [ ] Log shows expected output.
- [ ] For notification jobs: labeled selftest delivered successfully.
- [ ] Old agent-based routine disabled if replaced.

## 6. Register
- [ ] Added to your Automation Inventory in `automation-review/SKILL.md`.
- [ ] Your watchdog/reaper still covers the fleet.
- [ ] Incident/handoff log updated if relevant.
