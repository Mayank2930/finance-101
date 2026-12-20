#!/usr/bin/env python3
"""Update the orchestration state file read by the dashboard.

  state.py set <agent> key=value [key=value ...]   merge fields into an agent
  state.py event <agent> <message>                 append a timeline event
  state.py stage <stage> <pending|active|done|failed>
  state.py task key=value ...                      top-level task fields

Agents: orchestrator, explorer, planner, coder, reviewer (state may override with agent_defs / stage_order). Special value "now" -> current epoch seconds.
"""
import fcntl, json, os, sys, time

STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")
STAGES = ["Explore", "Spec", "Code", "Verify", "Review", "Report"]


def load(f):
    f.seek(0)
    raw = f.read()
    s = json.loads(raw) if raw.strip() else {}
    s.setdefault("task", {})
    s.setdefault("agents", {})
    s.setdefault("stages", {k: "pending" for k in STAGES})
    s.setdefault("events", [])
    return s


def parse_kv(pairs):
    out = {}
    for p in pairs:
        k, _, v = p.partition("=")
        out[k] = time.time() if v == "now" else (None if v == "null" else v)
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    with open(STATE, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        s = load(f)
        cmd = argv[1]
        if cmd == "set":
            s["agents"].setdefault(argv[2], {}).update(parse_kv(argv[3:]))
        elif cmd == "event":
            s["events"].append({"t": time.time(), "agent": argv[2], "msg": " ".join(argv[3:])})
            s["events"] = s["events"][-60:]
        elif cmd == "stage":
            s["stages"][argv[2]] = argv[3]
        elif cmd == "task":
            s["task"].update(parse_kv(argv[2:]))
        else:
            print(__doc__); return 2
        s["updated"] = time.time()
        f.seek(0); f.truncate()
        json.dump(s, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
