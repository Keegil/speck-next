"""Compare the size and selected literal passages of two UTF-8 files."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--keep", action="append", required=True, metavar="TEXT",
                        help="preserve this exact passage (repeatable)")
    parser.add_argument("--limit", type=int, help="maximum candidate characters")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    try:
        source, candidate = (path.read_bytes().decode("utf-8")
                             for path in (args.source, args.candidate))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    passages = list(dict.fromkeys(args.keep))
    for passage in passages:
        if not passage.strip() or passage not in source:
            parser.error(f"--keep must name a nonblank passage in the source: {passage!r}")
    losses = [p for p in passages if candidate.count(p) < source.count(p)]
    over_limit = args.limit is not None and len(candidate) > args.limit
    print(json.dumps({
        "source_characters": len(source), "candidate_characters": len(candidate),
        "limit": args.limit, "over_limit": over_limit, "subjects": len(passages),
        "missing_or_changed": losses, "meaning": "requires independent review",
    }, ensure_ascii=False, indent=2))
    return int(bool(losses) or over_limit)


if __name__ == "__main__":
    raise SystemExit(main())
