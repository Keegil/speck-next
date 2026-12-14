"""Local positive and negative controls. No agent, network or user data."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import check


INIT = dict(type="system", subtype="init", cwd="/project", skills=sorted(check.SKILLS))
ANSWER = dict(type="assistant", message={"content": [{"type": "text", "text": "I ran judge"}]})
SUCCESS = dict(type="result", subtype="success", is_error=False)


def call(key="1", skill="judge", path=None, error=False):
    tool, data = ("Read", {"file_path": path}) if path else ("Skill", {"skill": skill})
    use = dict(type="tool_use", id=key, name=tool, input=data)
    result = dict(type="tool_result", tool_use_id=key, is_error=error, content="private text")
    return [dict(type="assistant", message={"content": [use]}),
            dict(type="user", message={"content": [result]})]


def report(key, *runs):
    return check.summarize(check.CASES[key], [
        check.observe([INIT, *run, ANSWER, SUCCESS]) for run in runs])


class SkillUse(unittest.TestCase):
    def test_invocations_reads_and_alternative(self):
        stats = report("experience", call(),
                       call(path=".claude/skills/experience/SKILL.md") +
                       call("2", path="/project/.agents/skills/speck-next/experience/SKILL.md"))
        self.assertEqual(stats["runs"], 2)
        self.assertEqual(stats["Skill"], {"judge": 1})
        self.assertEqual(stats["Read"], {"experience": 1})
        self.assertEqual((stats["missed"], stats["unexpected"]), (0, {}))

    def test_counts_failed_calls_separately_from_text_listing_and_foreign_files(self):
        stats = report("judge", [], call(error=True), call(path="/other/.claude/skills/judge/SKILL.md"))
        self.assertEqual(stats["listed"]["judge"], 3)
        self.assertEqual(stats["failed"], {"judge": 1})
        self.assertEqual(stats["missed"], 3)
        self.assertEqual((stats["Skill"], stats["Read"]), ({}, {}))

    def test_unwanted_and_missing_can_coexist(self):
        self.assertEqual(report("typo", [], call())["unexpected"], {"judge": 1})
        stats = report("map", call(), call() + call("2", "map-build"))
        self.assertEqual(stats["unexpected"], {"judge": 2})
        self.assertEqual(stats["missed"], 1)

    def test_incomplete_and_failed_runs(self):
        for events in ([ANSWER], [SUCCESS], [*call()[:1], SUCCESS],
                       [ANSWER, dict(SUCCESS, is_error=True)], [ANSWER, SUCCESS, SUCCESS]):
            with self.assertRaises(ValueError):
                check.observe(events)

    def test_cli_repeats_missing_and_malformed(self):
        with tempfile.TemporaryDirectory() as tmp:
            command = [sys.executable, "-B", check.__file__, tmp, "--case", "judge"]
            lines = "\n".join(map(json.dumps, [INIT, *call(), ANSWER, SUCCESS]))
            for name in ("judge.jsonl", "judge.2.jsonl"):
                (Path(tmp) / name).write_text(lines)
            run = subprocess.run(command, text=True, capture_output=True, timeout=5, check=True)
            self.assertEqual(json.loads(run.stdout)["judge"]["Skill"], {"judge": 2})
            self.assertNotIn("private text", run.stdout)
            (Path(tmp) / "judge.jsonl").write_text("private text")
            run = subprocess.run(command + ["--case", "map"], text=True, capture_output=True, timeout=5)
            self.assertEqual(run.returncode, 1)
            self.assertNotIn("private text", run.stdout + run.stderr)
            output = json.loads(run.stdout)
            self.assertEqual(output["judge"]["invalid"], ["judge.jsonl"])
            self.assertEqual(output["map"]["runs"], 0)
            self.assertEqual(output["judge"]["runs"], 1)


if __name__ == "__main__":
    unittest.main()
