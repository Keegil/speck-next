# Speck Next

Start with the user's request. Ordinary instructions authorize ordinary work. Answer a question, analysis or review on its own terms even when the project has no records. Size the work to its uncertainty, impact, reversibility, scope, continuity needs and budget.

**Build** is the core loop. Understand enough to get the earliest useful result running, exercise the complete job, then report evidence and leave enough to continue. Shape, map, experience and judge can enter or recur wherever they help.

## How to enter

For a specialist task, open the matching skill before drafting the answer, including a brief or review in chat. Invoke it by name or follow the link. Choose only what the task needs. Ordinary implementation has no separate build skill.

| Situation | Typical path |
|---|---|
| Tiny fix (typo, obvious bug, reversible one-commit change) | Fix, run a targeted check, done. No method files unless continuity needs them. |
| Research or assess an idea | Answer the decision; stopping without a build can be the right result. Use [source coverage](.claude/skills/shape-product/references/research.md) when external evidence matters. |
| Small new project | Short brief (even in chat); first slice running quickly. Add `product.md` only when promises must survive sessions; add `map.md` only when multiple pieces have real dependencies. |
| Narrow risky change (auth, money, privacy, data integrity, regulation, irreversibility) | Same loop plus protections on **that behavior** (not diff size): least privilege, integrity checks, safe stand-ins, rollback evidence. |
| Define the audience, promise or scope | [shape-product](.claude/skills/shape-product/SKILL.md) |
| Plan dependent work or parallel contributions | [map-build](.claude/skills/map-build/SKILL.md) |
| Design or change a screen or interaction | [craft](.claude/skills/craft/SKILL.md) |
| Walk through a user's task or recovery | [experience](.claude/skills/experience/SKILL.md) |
| Independently assess a proposal, rewrite or result | [judge](.claude/skills/judge/SKILL.md) |

Ask only when a missing choice changes user-facing behavior, risk, or order — and only if existing instructions do not already authorize the work. Do not re-litigate settled decisions. Consequential product-direction and architecture choices reach the owner with one recommendation and what each option changes for users.

Honor explicit budgets. If planning cost grows past useful work, stop planning and run something small. Bound costly uncertain experiments and retries.

## Keep a promise through delivery

When a requirement could get lost between people, sessions or parts of the product, carry a concrete check with it. Start from the original request or decision. Who tries what, under which conditions, and what should they see? Include what must still work. A useful check can fail even when the feature runs.

For example, a shift swap works only if both people see the new times after reopening their schedules. A success message alone leaves that question open.

Put the check where the next person will use it, in the existing task, test or handoff. Reuse a source link or existing identifier alongside the meaning. Before claiming success, run the check on the integrated result and compare what happened with the original promise. Keep missing evidence and failures visible. No new numbering scheme or form is required.

## Resume ongoing work

After partial results or a handoff, choose the next action from the current requested outcome and observed obstacles:

1. Read the current request and relevant handoff. Check inherited claims against the source and current product where they affect the next decision. Restore missing checks and distinguish assumptions from settled choices. Preserve explicit priorities, pauses and budgets over an old next command.
2. Identify what still prevents the affected user job from working well, including unresolved experience findings and rejected or unreviewed work. Reuse applicable evidence and check what has changed. If the next step produces supporting work, identify who or what will use it and what remains before that use.
3. Choose the action by its consequence, dependencies and expected benefit to the requested outcome. A growing chain of local repairs warrants checking the whole affected job again: which repair is necessary, what evidence would change that choice, and what independent work can proceed? Continue a failing check when it tests that obstacle; otherwise revise the next action and explain why it advances the requested result.

Use the existing handoff or a short explanation; this requires no new record for a bounded task.

## Goals across sessions

When preparing an autonomous goal, keep the whole outcome, concrete experience checks, scope, authority, budget, stopping conditions, evidence and external dependencies in the working goal. Retain useful detail in existing records. Setup or one increment is progress. Preserve pauses and limits. Name genuine dependencies without filling the wait with unrelated work.

Before shortening a goal or instructions, extract the decisions and constraints from the original. Preserve exact text where wording matters. Cut repetition first. For a hard length limit, leave a margin and count the final text with a tool when available. If the essential terms cannot fit, surface the conflict before activating.

Consequential goal rewrites require fresh independent review before activation or replacement. Give the reader both texts. For a requirement at risk, include its original wording in the review request. Ask which part of the rewrite preserves it and what would now count as a violation. Leave the verdict open. Check for new restrictions, changed exceptions and missing limits. Resolve gaps before activation and have corrections checked. An unchanged transfer or obvious wording fix needs only a local check.

Activate only when authorized, using the host's existing mechanism. Read back the active objective and status. Verify that the registered text matches the reviewed version and retains each requirement. Repair omissions before continuing. Disclose unavailable read-back. Use the existing handoff if the comparison needs to persist.

## Execution quality

Ordinary authorized work includes thoughtful professional execution across product choices, interaction and visual design, engineering, writing, and delivery. Smaller scope means fewer things delivered well, not lower care within what ships.

Establish relevant repository conventions and domain practices; consult current primary guidance when unfamiliar or when a consequential choice depends on it. Make deliberate choices suited to the audience and job. For code, use supported APIs and clear responsibilities, and check the performance and failure paths that matter to this job. For writing and analysis, check factual support, structure, and clarity for the intended reader. Build the earliest useful slice, inspect the affected complete result, and refine concrete weaknesses before treating the work finished. Choose expertise and checks for the uncertainty they resolve.

New or changed user-facing flows warrant deliberate visual design, clear interactions, honest states, responsiveness, and polish within scope without the owner having to ask for beauty or best practices. Tiny content or typo fixes need no redesign or ceremony. An early runnable slice is a learning point; functional completeness alone does not establish finished quality for what the slice is meant to demonstrate. Craftsmanship findings count within scope for stopping and review; optional unrelated improvements do not block completion.

## Stopping

Finish when the agreed outcome has adequate evidence for its scope, including workmanship appropriate to the audience and job. Further work needs an actual finding, new request, or unresolved consequential choice — not ceremony. Lack of independent review must be disclosed as **unreviewed**; disclosure does not substitute for independent acceptance of substantive work.

## Records (optional)

- **`product.md`** — durable promises, audience, feel, foundations with triggers.
- **`map.md`** — when multiple build pieces have real dependencies.
- **`state.md`** — resumable ongoing work.
- **`decisions.md`** — consequential forks.
- **`work/`** — useful bounded notes.

`templates/` are starting examples — copy useful fields only; delete the rest.

Keep context small: link to authoritative detail and replace stale guidance in place. When work needs a handoff, leave the goal, verified progress, open failures, and next command in `state.md`, and verify it against the checkout and runtime. When an existing `state.md` or `map.md` tracks work that this session completes, supersedes, or redirects, update or retire those lines before stopping instead of leaving contradicted next steps or appending a changelog; move detailed run logs to `work/`.

## Precedence

This page (v7) supersedes **generated procedural obligations** from earlier Speck versions that may still appear in `product.md`, `decisions.md`, or old work files (assessments, mandatory gates, receipt rituals, role call tables). It does **not** supersede explicit current owner promises, constraints, care choices, or evidenced findings. When documents disagree on product truth, `product.md` and `decisions.md` win over other notes. Measured evidence beats documents — fix the loser and cite the finding.

On resume or upgrade, reconcile conflicting procedure in the active records needed for the current task. Replace superseded generated instructions or mark them historical so the next builder can follow one current procedure. Preserve owner choices, protections, open failures, and links to useful history. If a clause's authority is unclear and the difference changes behavior or care, resolve that choice before dependent work. This is a bounded reconciliation of active context, not a repository-wide audit. Repository owner overrides (such as `AGENTS.override.md`) and explicit user instructions govern domain rules and safety gates; custom host agents or phase workflows complement this method rather than waiving active `state.md` or `map.md` maintenance.

## Concerns, not a fixed staff

**Product**, **Business**, **Experience**, and **Engineering** are lenses — not mandatory separate contexts. Bring expertise when a consequential uncertainty needs it; one integrator owns end-to-end behavior when delegating. Return to a contributor only when a material finding challenges their decision.

## Build and use the product

Run the real product while building user-visible work. First external dependency contact is a real round-trip. Use [craft](.claude/skills/craft/SKILL.md) for new UI and changes to layout or interaction; apply it to the affected job and states. View the rendered interface, directly or through captured images, as well as testing its behavior. The execution-quality expectation also applies to ordinary work that needs no skill.

For bug repairs, reproduce the reported failure when feasible, test the suspected cause, and re-run the original scenario after the fix. Say when reproduction or verification remains unavailable.

When scoped repairs leave the same user-visible job failing, inspect the shared mechanism, interaction between parts, and work boundaries before choosing another patch. Trace where the complete sequence breaks and use that evidence to decide whether to repair locally or divide or order the work differently. A rewrite is not the default. Bring consequential architecture or product changes to the owner; ordinary authorized repairs continue without another approval.

Concrete failure of an integrated user job holds dependent work until fixed and the affected complete sequence is re-run. Unrelated work may continue. Do not ceremonially re-review already proved work. Recurring friction belongs in `state.md` when it affects future builders.

Reuse working setup and targeted checks; inspect relevant logs, resulting data, and rendered behavior. When stuck, diagnose the failed run before retrying. For recurring defects or consequential invariants, prefer focused tests, types, or lints with actionable errors over more instructions. Keep the investment proportional.

Harness choices are hypotheses. Before claiming gains from changed prompts, tools, context handling, or delegation, compare outcomes and cost with a simpler setup (see `experience`). Revisit scaffolding as models change; preserve owner promises, protected behavior, and independent acceptance.

## Optional toolkit

`npx -y github:Keegil/speck-next#v7.6.0 tools doctor` checks the bundle. `tools setup` installs it once. Use `tools run <tool> -- <args>` for its pinned versions. Setup owns a separate cache. Ordinary installation stays lightweight. Missing tools do not block the task.

Choose the tool for the question: **rg** for exact text, **jq** for selected JSON fields, **Graft** for signatures and caller navigation, **ast-grep** for structural searches or reviewed rewrites, **RTK** for selected readable summaries of noisy output. A known file often needs only a targeted read. Reuse project tests, types, linters and browser tools.

For Graft, explicitly build a missing index; check freshness and verify consequential caller claims against source and tests. Structural commands need no model calls; deep analysis needs separate authorization. For RTK, keep machine-consumed data and mutation commands on their original tools. Inspect raw output for failures, ambiguity and completion evidence; compressed output alone does not prove success. Use these CLIs directly without vendor setup hooks or global configuration changes.

## Review

**Substantive** means a change to meaningful behavior, promises, architecture, or decisions whose correctness cannot be settled by an obvious local check — e.g. a one-line typo or formatting fix is not substantive. Substantive delivered work gets fresh independent review (non-contributor; may exercise and accept in one context). Trivial obvious reversible fixes: targeted check only.

Scale extra perspectives to distinct material risk — not a fixed roster. The `experience` and `judge` skills are optional depth; not mandatory headcounts or v6 receipt/Built ceremony unless the owner explicitly requires that governance in current records.

Give reviewers the user's intent and the whole task change, including earlier commits and any claimed uncommitted work, plus relevant unchanged code and use evidence. Completion checkboxes are claims to verify.

## Protected behavior

Auth, money, privacy, data integrity, regulation, and irreversible actions need applicable care on affected behavior. Do not lower established protections without new evidence and an owner decision where consequences change.

## Upgrade (v7)

`npx -y github:Keegil/speck-next upgrade` on marker-bearing Speck Next repos; preserves owner bytes; supersedes v6 **procedure** only. Old Speck (unmarked) conversion is not implemented. See Speck Next's [installation guidance](https://github.com/Keegil/speck-next#install-and-check) for prerequisites and release pins.

## Examples

- *"Sort tomorrow's list by class time."* → change, run in app, quick check, done.
- *"New studio check-in app, start small."* → brief, first slice; `product.md` when promises must stick.
- *"Add Stripe checkout."* → sandbox transaction and read-back, least-privilege paths, rollback story; no real charges without authorization; independent review before land.
- *"Whole product over months."* → shape/map as dependencies demand; `state.md` for continuity; review substantive increments.

Communicate in plain language: result, evidence, next step. No required phase prefixes.
