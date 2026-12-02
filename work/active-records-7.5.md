# Active-record continuity and managed-block upgrades — 7.5

The owner requested a method and upgrader improvement after observing a multi-PR drift pattern in an active product repository: `AGENTS.md` was present, yet bounded incremental PRs left `state.md` growing as a reverse-chronological changelog with superseded next steps, `map.md` still listed already-shipped phases as future plans, custom host-agent workflows took precedence in chat without reconciling active repo records, and upgrading `AGENTS.md` collided with framework-managed `<!-- BEGIN:nextjs-agent-rules -->` blocks written by Next.js 16 `next dev`. Concrete private product details remain in that product repository.

## The change

1. **In-place reconciliation of existing active records (`AGENTS.md`, `templates/state.md`, `map-build`, `judge`):**
   - `Records (optional)` remains optional when absent: tiny fixes in repositories without active tracking create zero method files.
   - When an existing `state.md` or `map.md` tracks work that the current session completes, supersedes, or redirects, the builder updates or retires those lines in place before stopping instead of leaving contradicted next actions or growing `state.md` as an append-only changelog; detailed run and rollout logs belong in `work/`.
   - `Precedence` clarifies that repository owner overrides (`AGENTS.override.md`) and explicit user instructions govern domain rules and safety gates, while custom host agents or phase workflows complement Speck Next rather than waiving active `state.md` or `map.md` maintenance.
   - `map-build` retires completed increments in `map.md` and `state.md`, and `judge` checks existing `state.md`, `map.md`, and `decisions.md` for contradicted next steps or completed phases left marked pending.
2. **Framework-managed `AGENTS.md` block preservation (`bin/speck-next.js`):**
   - `upgrade` preserves well-formed delimited Next.js blocks (`<!-- BEGIN:nextjs-agent-rules -->...<!-- END:nextjs-agent-rules -->` and `<!-- BEGIN:nextjs-agent-feedback -->...<!-- END:nextjs-agent-feedback -->`) at the end of `AGENTS.md` while refreshing the canonical Speck Next method surface above them and recording the exact canonical `methodSurfaceSha256` in `.claude/speck-next.json`.
   - `install` accepts a fresh repository whose `AGENTS.md` contains exclusively those well-formed framework-managed blocks (and no `CLAUDE.md` or marker), while still refusing any custom owner instructions, symlinks, or malformed/duplicate markers untouched.

No new skill, installed file, mandatory ceremony, or runtime dependency is added.

## Validation and limits

Deterministic checks (`bash devsuite/run.sh`) cover the release surface, link and version pins, toolkit controls, transactional install/upgrade preservation, and positive/negative controls for Next.js managed blocks (both source and `npm pack` tarballs, CRLF and `\r\r\n` idempotency, symlinked `AGENTS.md` localization, concurrent `AGENTS.md` rewrite refusal during staging, custom-instruction refusal on `install`, and transactional refusal on unclosed, truncated, legacy, reversed, duplicate, or invalid-UTF-8 markers).

Instruction wording cannot by itself guarantee model compliance across every future session; independent review and adopter upgrade verify package integrity and clear guidance rather than claiming universal behavioral proof.
