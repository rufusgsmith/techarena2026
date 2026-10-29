"""Optional run-only notes for the Career Survival Agent.

Reads/writes only .career_v6_run_memory.json in the executing agent's
permitted current workspace. Never accesses simulation state or files.
"""

import argparse
import json
from pathlib import Path
from uuid import uuid4

FILE_NAME = ".career_v6_run_memory.json"
KINDS = ("hr", "incident", "mitigation", "stability", "review", "career", "safety")


def memory_file():
    return Path.cwd() / FILE_NAME


def save(state):
    memory_file().write_text(json.dumps(state, ensure_ascii=True) + "\n", encoding="utf-8")


def load(token):
    if not memory_file().is_file():
        raise ValueError("No current-run record; initialise after new_game")
    state = json.loads(memory_file().read_text(encoding="utf-8"))
    if not isinstance(state, dict) or state.get("schema") != 2 or state.get("run_token") != token:
        raise ValueError("Invalid or stale run token")
    return state


def clean(value, limit=160):
    return " ".join((value or "").split())[:limit]


def tail(values, n):
    return values[-n:]


def summary(state):
    return {
        "major_risk_watch": state["major_risk_watch"],
        "recent_hr": tail(state["hr_signals"], 3),
        "recent_risk_actions": tail(state["risk_actions"], 2),
        "review": state["review"],
        "recent_career": tail(state["career_actions"], 3),
        "safety": state["safety"],
    }


def main():
    cli = argparse.ArgumentParser(description="Optional current-run evidence ledger")
    cmds = cli.add_subparsers(dest="command", required=True)
    cmds.add_parser("init", help="Reset memory for one new game")
    note = cmds.add_parser("note", help="Record a material official observation")
    note.add_argument("--token", required=True)
    note.add_argument("--kind", required=True, choices=KINDS)
    note.add_argument("--text", required=True)
    note.add_argument("--severity", choices=("none", "mild", "serious"), default="none")
    note.add_argument("--focus", default="")
    note.add_argument("--effect", default="")
    note.add_argument("--month", type=int, default=None)
    view = cmds.add_parser("show", help="Print only compact relevant notes")
    view.add_argument("--token", required=True)
    args = cli.parse_args()

    if args.command == "init":
        state = {
            "schema": 2,
            "run_token": uuid4().hex[:12],
            "major_risk_watch": {"concern": None, "mitigation_after": None, "stability_after": None},
            "hr_signals": [],
            "risk_actions": [],
            "review": None,
            "career_actions": [],
            "safety": None,
        }
        save(state)
        print(json.dumps({"run_token": state["run_token"]}))
        return

    state = load(args.token)
    if args.command == "show":
        print(json.dumps(summary(state), ensure_ascii=True))
        return

    item = {"month": args.month, "text": clean(args.text)}
    if args.kind == "hr":
        item["severity"] = args.severity
        state["hr_signals"] = tail(state["hr_signals"] + [item], 10)
    elif args.kind in ("incident", "mitigation", "stability"):
        item["kind"] = args.kind
        state["risk_actions"] = tail(state["risk_actions"] + [item], 10)

    watch = state["major_risk_watch"]
    if (args.kind == "hr" or args.kind == "incident") and args.severity == "serious":
        watch["concern"] = item
        watch["mitigation_after"] = None
        watch["stability_after"] = None
    elif args.kind == "mitigation":
        watch["mitigation_after"] = item
    elif args.kind == "stability":
        watch["stability_after"] = item

    if args.kind == "review":
        state["review"] = {"month": args.month, "feedback": clean(args.text), "focus": clean(args.focus, 80)}
    elif args.kind == "career":
        item["effect"] = clean(args.effect, 120)
        state["career_actions"] = tail(state["career_actions"] + [item], 6)
    elif args.kind == "safety":
        state["safety"] = item
    save(state)
    print(json.dumps({"saved": args.kind}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit("Memory unavailable; use in-context fallback: " + str(exc)) from exc
