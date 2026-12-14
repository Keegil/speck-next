# Which skills did the agent use?

Run the six prompts in [cases.json](cases.json) against a clean Speck installation.
Give a fresh Claude Code process only the prompt field each time. Use the same
host settings and budget for each version. Allow Read and Skill, disable other
tools, and save `--output-format stream-json --verbose` stdout privately outside
the checkout. Record process exit, model, version, time and usage separately.
Discard failed processes from the comparison and report the failures.

Name each file after its case, such as `map.jsonl` or `map.1.jsonl` and
`map.2.jsonl` for repeats. Keep each version in its own directory.

```sh
python3 -B devsuite/skill-use/check.py /path/to/traces
python3 -B devsuite/skill-use/test_check.py
```

Use `--case map` for a subset. If the host omits its working directory,
supply the installation path with `--root`. Exit 1 means missing or invalid
traces. Differences in skill choice are observations for review.

Counts are per completed run. `listed` records catalog entries, `Skill` successful
invocations by name, and `Read` successful reads of a local skill file. These
can overlap. `failed` records unsuccessful tool calls. `missed` counts runs with
no successful use of an expected or allowed skill. `unexpected` counts use
outside that set. The typo prompt expects none.

This checks the five Speck names in top-level tool events. Avoid other skills
with matching names. Indirect loads, custom aliases and child agents can escape
observation. Inspect the answers separately, including booking recovery, the
email failure and whether the typo got a one-line response. A visible tool call
alone says nothing about the quality of the answer.
