# Active-record continuity and managed-block upgrade review

An independent fresh-context reviewer accepted the `7.5.0` candidate delta against `0d74cad` after repairing four edge cases found in the initial review round:

1. Concurrent rewrites of `AGENTS.md` (or a linked referent) while earlier roots are staged now fail final revalidation before any path is swapped, leaving the target untouched.
2. Symlinked `AGENTS.md` entries (`linked-file`) preserve their managed framework blocks when localized during `upgrade` without modifying the external referent, while `install` continues to refuse symlinked `AGENTS.md`.
3. Line-ending normalization (`\r\n|\r` to `\n`) is idempotent across consecutive upgrades, including unusual `\r\r\n` sequences.
4. Truncated, legacy (`NEXT-AGENTS-MD`), reversed, duplicate, overlapping, and invalid-UTF-8 Next.js marker prefixes refuse untouched rather than discarding damaged blocks.

The second independent review executed all 35 deterministic checks, 98 adversarial scenarios, `devsuite/surface-check.py` (twenty regular files including marker, 51,458 bytes, five skills, one discovery link), and a public-identifier/secret scan across all ten changed or added files, finding zero blocking issues. Instruction updates remain guidance rather than proof of universal model compliance across future sessions.
