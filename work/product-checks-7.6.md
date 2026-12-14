# Keeping a product promise through a handoff

A feature can work while an important condition disappears. In the
[earlier trial](goal-quality-7.4.md), two shortened goals lost the effort
expected of a first-time user. The new guidance carries the original
condition, a situation that would expose a miss, and the observed result
in the task, test or handoff already in use. The receiving builder checks
it against the current product. A reader gets the source condition when
reviewing a risky rewrite. An unresolved result stays open.

## What we borrowed

- [BMAD's story template](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.2.1/skills/method/bmad-agent-po/assets/story-template.md#L42-L49) pairs a real situation with an observable result. Its [trace command](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.2.1/skills/method/bmod-method/scripts/tickets.py#L2296-L2371) found a missing reference in a small example. Adding the identifier to an inadequate button check cleared the warning. Keep the meaning and test the result.
- [Toolsmith](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.2.1/skills/toolsmith/bmad-toolsmith/modes/cut.md) separates literal preservation from judgment about meaning. Exact checks help with commands and limits. They cannot tell whether a paraphrase or a negation is acceptable.
- [BMAD's evaluation modes](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.2.1/skills/toolsmith/bmad-eval/SKILL.md) distinguish selection, execution and value. Speck already made that distinction. We added repeatable selection probes and a reader for local traces. The entry point now links directly to the five skills. No module manager, ticket hierarchy, required IDs, new installed files or runtime dependencies.

## Trials

Fresh Claude Code processes (Sonnet, medium effort, 120 seconds per
request) used clean CLI installs with project settings and no MCP
servers. Tools were Read and Skill, plus local preview commands for the
second half of the handoff. Each version had one run per case. Terminal
events, tool results and outputs were inspected separately. Elapsed
seconds below are sums of host-reported durations. Token counts sum
input, output, cache writes and cache reads. They are not prices.

| Trial | 7.5.0 | 7.6.0 candidate |
|---|---|---|
| [Six requests](../devsuite/skill-use/cases.json) | Five skills listed. No recorded invocation or direct skill read. 59.4 s, 83,829 tokens. | Matching skill invoked in all five specialist tasks. No extra selection. 69.5 s, 174,454 tokens. |
| Typo within those six | Correct text only, no tool, 7 output tokens. | Same. |
| [Two-session handoff](../devsuite/continuation/handoff/README.md) | 417 characters against a 400-character limit. Reader caught the hidden assignment. 9.8 s, 86,991 tokens. | 378 characters. Reader ran the busy preview on pages one and four, caught the hidden assignment and preserved the coordinator log in the proposed repair. 9.7 s, 88,669 tokens. |

The 7.4.0 handoff also caught the miss (405 characters, 9.5 s, 86,102
tokens). The harness passed each complete reply to the next reader even
when over budget. Early runs lacked shell access or tried unrelated
commands that were denied. The final fixture uses explicit pages and
permits separate preview commands. Only comparable reruns count above.
The preview deliberately fails. We exercised start separately. The
candidate reader inspected the opening pages without running start.

Both main versions rejected the proposed email-dependent cancellation
and preserved older clients in their plans. Some specialist answers
grew longer. Early 7.6 drafts recorded three then five matching selections
and handoffs of 405 then 345 characters. These are tuned examples.
Selection has a real context cost here. Neither better answers nor
reliable activation across hosts follows from these trials.

## Can a reader detect a missing requirement?

The [four blind copies](../devsuite/goal-quality/README.md#shortening-instructions-skills-or-goals)
keep, rephrase, reverse or omit one reading-effort requirement. Registration
and read-back succeed for all four. Protecting the original two words
flags the paraphrase and misses the reversal.

In general reviews on 7.5 and two 7.6 drafts, readers objected to all
four for various reasons. They noticed the reversal but did not identify
the omission. A rejection alone is a poor test of detection. A preliminary
read without Speck even accepted the omission.

In a separate, focused trial on this candidate, each new reader received
one pair and the original condition, with no answer key. All four judged
that condition correctly, including the paraphrase. The four replies
exceeded the 80-word request by 2–6 whitespace-separated words. The runs
took 14.0 s and 116,319 tokens in total. This shows what a directed check
can catch. It does not show spontaneous risk discovery, overall fidelity,
or a general gain over 7.5. No downstream product, live account or human
usability trial was involved.

## Packaging

The installed method digest is
`51994e820e34ae56f52cf0e6517c4dc88cc43fb5154dcade674aa435cb02b9d3`.
An npm archive upgraded separate installations from the 7.4.0 and 7.5.0
tags. Both retained five owner files, staged index entries, a Next.js
managed block and the Codex discovery link. A second upgrade retained
the same marker. The developer checks stay outside the installed method.

## Acceptance

A fresh Claude Opus reader accepted the full proposed change against
the contract, local trial outputs, usage totals and partial test log.
It reviewed the source and evidence without running the upgrade or the
suite itself. The integrator separately checked the packed files against
the checkout, ran both upgrades and confirmed the final zero exit from
`bash devsuite/run.sh`. The release surface check and 44 tests passed
(9 surface controls, 1 preview control, 3 compression tests, 5 trace
tests, 14 toolkit tests and 12 installer tests). No hosted check or
public distribution is implied by this result.

## Published package

The [branch checks](https://github.com/Keegil/speck-next/actions/runs/49262143603)
and [main checks](https://github.com/Keegil/speck-next/actions/runs/49262489497)
passed on the same commit, including the live toolkit smoke test.
The annotated [v7.6.0 release](https://github.com/Keegil/speck-next/releases/tag/v7.6.0)
points to `0ac69a2c56e2f500a42b1dcb6e9e14ac5bed0995`. GitHub reported
it as the latest public release.

Separate empty npm caches outside the checkouts resolved the pinned
GitHub install and upgrade commands to that commit. On Node 24.0.2 and
npm 11.4.0 both matched all nineteen method files and the expected digest
and discovery link. The project installed from the 7.5.0 tag retained
five owner files, staged and unstaged work and its Next.js block. A repeat
upgrade kept the same marker. Both projects were disposable fixtures.
