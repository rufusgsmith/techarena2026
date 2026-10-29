"""Optional in-run memory for Career Survival Agent V6.

This script reads and writes only .career_v6_run_memory.json in the current
working directory. It never reads the simulator, engine, logs, or private data.
Start each game with 'init'; each game gets a new token and a fresh record.
Use only from an authorised, writable agent run workspace.
"""

import argparse
import json
from pathlib import Path
from uuid import uuid4

FILE_NAME = ".career_v6_run_memory.json"
VALID_KINDS = ("hr", "incident", "mitigation", "stability", "review", "career", "safety")


def get_path():
    return Path.cwd() / FILE_NAME


def save(state):
    # A single agent writes one small file, only within its current workspace.
    get_path().write_text(json.dumps(state, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")


def load(token):
    path = get_path()
    if not path.is_file():
        raise ValueError("No memory for this run; initialise after new_game")
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("schema") != 1 or state.get("run_token") != token:
        raise ValueError("Run token mismatch; never reuse memory from another game")
    return state


def limited(text):
    return (text or "").strip()[:260]


def short(items, limit):
    return items[-limit:]


def compact(state):
    return {
        "risk_signals": short(state["risk_signals"], 5),
        "risk_actions": short(state["risk_actions"], 4),
        "review": state["review"],
        "career_actions": short(state["career_actions"], 4),
        "safety": state["safety"],
        "note": "Positive HR feedback alone does not erase prior warnings. Interpret evidence; no hidden risk score is inferred.",
    }


def main():
    parser = argparse.ArgumentParser(description="In-run agent memory; current workspace only")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="Start an independent game; reset this memory")
    p = sub.add_parser("note", help="Record a fact from official observations or an action")
    p.add_argument("--token", required=True, help="Opaque run token printed by init")
    p.add_argument("--kind", required=True, choices=VALID_KINDS)
    p.add_argument("--text", required=True, help="Short factual description, not instructions")
    p.add_argument("--severity", choices=("none", "mild", "serious"), default="none")
    p.add_argument("--focus", default="", help="Manager feedback bottleneck, if any")
    p.add_argument("--effect", default="", help="Observed difference, not predicted effects")
    p.add_argument("--month", type=int, default=None)
    show = sub.add_parser("show", help="Read the compact current-run record")
    show.add_argument("--token", required=True)
    args = parser.parse_args()

    if args.command == "init":
        state = {
            "schema": 1,
            "run_token": uuid4().hex,
            "risk_signals": [],
            "risk_actions": [],
            "review": None,
            "career_actions": [],
            "safety": None,
        }
        save(state)
        print(json.dumps({"run_token": state["run_token"], "status": "fresh_run"}))
        return

    state = load(args.token)
    if args.command == "show":
        print(json.dumps(compact(state), ensure_ascii=True))
        return

    note = {"month": args.month, "text": limited(args.text)}
    if args.kind == "hr":
        note["severity"] = args.severity
        state["risk_signals"] = short(state["risk_signals"] + [note], 12)
    elif args.kind in ("incident", "mitigation", "stability"):
        note["kind"] = args.kind
        state["risk_actions"] = short(state["risk_actions"] + [note], 12)
    elif args.kind == "review":
        state["review"] = {"month": args.month, "feedback": limited(args.text), "focus": limited(args.focus)}
    elif args.kind == "career":
        note["effect"] = limited(args.effect)
        state["career_actions"] = short(state["career_actions"] + [note], 8)
    elif args.kind == "safety":
        state["safety"] = note
    save(state)
    print(json.dumps({"saved": args.kind, "month": args.month}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        raise SystemExit("Memory unavailable; use in-context fallback: " + str(exc)) from exc
