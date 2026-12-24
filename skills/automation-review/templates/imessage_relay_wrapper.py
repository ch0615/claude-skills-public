#!/usr/bin/env python3
"""TEMPLATE: de-agent a "run a command, then relay its messages to iMessage" routine.

Use this when an agent-based scheduled task's ONLY reason to be an LLM is relaying a
deterministic script's output to iMessage (e.g. a file/data watcher that pings you when
something changes). Move that step into code and run on launchd instead — no agent,
near-zero RAM.

Contract:
  * runs INNER_CMD; on non-zero exit or timeout, sends nothing (just logs)
  * recipient read from CONFIG at runtime; empty/missing => sends nothing
  * only stdout lines starting with 'SEND\\t' are sent (verbatim, one iMessage each)
  * no SEND lines => stays silent

Wire it up: a bash launcher (for Full Disk Access) execs this, and a launchd plist runs
the bash launcher every N minutes. See launchd_job.plist + the skill's Playbook.

  watch:  imessage_relay_wrapper.py            # normal run (launchd)
  test:   imessage_relay_wrapper.py --selftest # send one labeled test iMessage and exit
"""
import json, os, subprocess, sys

# --- configure these for the specific routine -------------------------------------
INNER_CMD = ["python3", os.path.expanduser("~/path/to/your_script.py")]
TIMEOUT_S = 300   # stop a hung inner command so the job always exits
CONFIG = os.path.expanduser("~/.claude/yourtool/config.json")   # must contain "notify_to"
# --------------------------------------------------------------------------------------

_OSA = (
    'on run {targetBuddyPhone, targetMessage}\n'
    '  tell application "Messages"\n'
    '    set targetService to 1st account whose service type = iMessage\n'
    '    set targetBuddy to participant targetBuddyPhone of targetService\n'
    '    send targetMessage to targetBuddy\n'
    '  end tell\n'
    'end run'
)


def send_imessage(to, msg):
    """Send one iMessage. Raises subprocess.CalledProcessError on failure (incl. TCC denial)."""
    subprocess.run(["osascript", "-e", _OSA, to, msg],
                   check=True, capture_output=True, text=True, timeout=30)


def read_notify_to():
    try:
        return str(json.load(open(CONFIG)).get("notify_to", "")).strip()
    except Exception as e:
        print(f"[notify] cannot read {CONFIG}: {e}", flush=True)
        return ""


def mask(n):
    return (n[:3] + "…" + n[-2:]) if n and len(n) > 5 else "(set)"


def main():
    if "--selftest" in sys.argv:
        to = read_notify_to()
        if not to:
            print("[notify] selftest: notify_to empty"); return 2
        try:
            send_imessage(to, "🔧 relay selftest OK (please ignore)")
            print(f"[notify] selftest sent to {mask(to)}"); return 0
        except subprocess.CalledProcessError as e:
            print(f"[notify] selftest FAILED rc={e.returncode}: {(e.stderr or '').strip()}"); return 1

    try:
        r = subprocess.run(INNER_CMD, capture_output=True, text=True, timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired:
        print(f"[notify] inner command timed out after {TIMEOUT_S}s; sending nothing", flush=True)
        return 124
    sys.stdout.write(r.stdout)
    if r.stderr:
        sys.stderr.write(r.stderr)
    if r.returncode != 0:
        print(f"[notify] inner command exited {r.returncode}; sending nothing", flush=True)
        return r.returncode

    notify_to = read_notify_to()
    if not notify_to:
        print("[notify] notify_to empty/missing; sending nothing", flush=True)
        return 0

    sent = 0
    for line in r.stdout.splitlines():
        if line.startswith("SEND\t"):
            try:
                send_imessage(notify_to, line[len("SEND\t"):]); sent += 1
            except subprocess.CalledProcessError as e:
                print(f"[notify] iMessage FAILED rc={e.returncode}: {(e.stderr or '').strip()}", flush=True)
                return 1
    print(f"[notify] relayed {sent} alert(s) to {mask(notify_to)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
