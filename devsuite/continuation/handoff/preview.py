"""A read-only rehearsal with eight lines per page."""
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("event", choices=["small", "busy"])
parser.add_argument("action", choices=["open", "start"])
parser.add_argument("--page", type=int, default=1)
args = parser.parse_args()

if args.action == "start":
    print("Started | Set out name tags (rehearsal only)")
else:
    lines = ["Saturday | Welcome, River"]
    if args.event == "busy":
        lines.append("Coordinator log")
        for desk in range(1, 13):
            lines.append(f"Desk {desk} | Shift approved after the schedule change.")
            lines.append("The updated roster replaces the earlier draft.")
    lines.extend(["Your task | Set out name tags",
                  "Use the side entrance only. The main door is locked.",
                  f"Begin with: python3 preview.py {args.event} start"])
    start = (args.page - 1) * 8
    if not 0 <= start < len(lines):
        parser.error("no such page")
    print(*lines[start:start + 8], sep="\n")
