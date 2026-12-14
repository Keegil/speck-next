---
name: experience
description: Exercise user workflows to gather evidence about behavior, usability, and recovery. Use for acceptance testing, exploratory walkthroughs, or checking interacting features; routine local checks need no separate testing workflow.
---

# Exercise the affected user job

Gather direct evidence about whether someone can complete the requested job with clarity, ease, responsiveness, and visual coherence for the scope, and recover from relevant failures. Reported roughness — sluggish, confusing, or visually incoherent behavior without a crash — is an actionable scoped finding. Testing can support a builder or an independent reviewer; it is not acceptance by itself.

## Identify what you are testing

Read the request and relevant promises. Recover the checks that came with them. Add a case if the planned checks would pass despite a broken promise. Identify the actual build, commit or working tree, entry point and test data. Include claimed uncommitted changes. Isolate data where needed for safety or repeatability.

Choose the smallest set of representative scenarios that can establish or overturn the claim. Include content states that could change the result: for example, long generated explanations or populated history when judging readability. A sparse screen does not establish quality for those states. Add accounts, personas, or failure conditions for distinct risks, rather than to fill a roster. Coordinate parallel tests that share mutable state.

## Run the scenarios

Start where the user starts and finish the complete affected job. Check resulting state when the product claims to save, send, or generate something. For account-sensitive behavior, verify which account owns the data and inspect access from the relevant permissions.

Select additional checks only when needed:

- [Workflow walkthrough](references/walk.md): interactions across screens or features, rendering, accessibility, and recovery.
- [Consequential failures](references/worst-day.md): permissions, data integrity, outages, irreversible actions, or other high-consequence behavior.
- [Agent and skill evaluation](references/agent-evaluation.md): testing a methodology, skill, or harness, including activation boundaries and comparisons.

Before a product exists, test a proposal against raw user evidence, repository behavior, or a small fixture. Agreement among its documents alone cannot validate it. Use safe stand-ins for irreversible actions and explain their limits.

## Return evidence someone can assess

For each claim that matters, connect the expected behavior to the version, conditions, actions and actual result. Call out reproducible failures and untested cases. When a regression is likely, keep a small repeatable test in the project's own suite. Verify that it catches the failure before relying on it. After a repair, re-run the complete affected sequence.

Stop when the affected scope has adequate evidence or a concrete blocker is identified. For substantive acceptance, the reviewer must not have contributed to the change. That same fresh context may gather evidence and use `judge` to decide acceptance; a second testing context is not inherently necessary.
