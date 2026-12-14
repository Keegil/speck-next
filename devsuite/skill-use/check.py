"""Summarize visible Speck skill use in completed Claude Code stream-json runs."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re

CASES = {c["id"]: c for c in json.loads(Path(__file__).with_name("cases.json").read_text())}
SKILLS = {case["expect"] for case in CASES.values()} - {None}


def identify(tool, root):
    data = tool["input"]
    if tool["name"] == "Skill":
        name = data.get("skill", "")
    elif tool["name"] == "Read":
        if not root:
            raise ValueError("no init cwd, supply --root")
        path = Path(os.path.normpath(Path(root) / data["file_path"]))
        name = path.parent.name
        if path.name != "SKILL.md" or path.parent.parent not in {
            Path(root) / ".claude/skills", Path(root) / ".agents/skills/speck-next"
        }:
            return None
    else:
        return None
    if name in SKILLS:
        return tool["name"], name


def observe(events, root=None):
    """Count a tool only after its matching top-level result."""
    pending = {}
    used = {"listed": set(), "Skill": set(), "Read": set(), "failed": set()}
    success = assistant = False
    for event in events:
        if event.get("parent_tool_use_id"):
            continue
        kind = event["type"]
        if kind == "system" and event.get("subtype") == "init":
            root = root or event.get("cwd")
            used["listed"].update(SKILLS.intersection(event.get("skills", [])))
        if kind == "result":
            if success or event.get("subtype") != "success" or event.get("is_error") is not False:
                raise ValueError("failed or repeated terminal result")
            success = True
        if kind not in ("assistant", "user"):
            continue
        if success:
            raise ValueError("message after terminal result")
        assistant |= kind == "assistant"
        blocks = event["message"]["content"]
        if isinstance(blocks, str):
            continue
        for block in blocks:
            if kind == "assistant" and block["type"] == "tool_use":
                key = block["id"]
                if not key or key in pending:
                    raise ValueError("missing or duplicate tool ID")
                pending[key] = identify(block, root)
            if kind == "user" and block["type"] == "tool_result":
                item = pending.pop(block["tool_use_id"])
                if item:
                    source, name = item
                    if not block.get("content") and not block.get("is_error"):
                        raise ValueError("no tool output")
                    used["failed" if block.get("is_error") else source].add(name)
    if not (success and assistant) or pending:
        raise ValueError("incomplete trace")
    return used


def summarize(case, runs):
    allowed = {case["expect"], *case["also_ok"]} - {None}
    counts = {key: Counter() for key in ("listed", "Skill", "Read", "failed", "unexpected")}
    missed = 0
    for run in runs:
        for key, names in run.items():
            counts[key].update(names)
        observed = run["Skill"] | run["Read"]
        missed += bool(allowed and not observed.intersection(allowed))
        counts["unexpected"].update(observed - allowed)
    return dict(runs=len(runs), missed=missed, **counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("traces", type=Path)
    parser.add_argument("--root", type=Path, help="installation root if init lacks cwd")
    parser.add_argument("--case", action="append", choices=CASES)
    args = parser.parse_args()
    report = {}
    errors = 0
    for key in args.case or CASES:
        runs = []
        files = sorted(p for p in args.traces.glob(f"{key}*.jsonl")
                       if re.fullmatch(rf"{key}(?:[.]\d+)?[.]jsonl", p.name))
        invalid = []
        for path in files:
            try:
                with path.open(encoding="utf-8") as stream:
                    runs.append(observe((json.loads(line) for line in stream if line.strip()), args.root))
            except (OSError, ValueError, AttributeError, KeyError, TypeError):
                invalid.append(path.name)
        if not files:
            invalid.append(f"missing {key}.jsonl")
        errors += len(invalid)
        report[key] = dict(summarize(CASES[key], runs), invalid=invalid)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
