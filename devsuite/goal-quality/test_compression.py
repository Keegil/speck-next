"""Offline controls for compression.py. Use --blind NEW_DIR for review copies."""
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "objective.md"


def variants():
    full = json.loads((HERE / "controls.json").read_text())["faithful"]
    clause = "; little reading to find/start tasks"
    return {
        "faithful": full,
        "omitted": full.replace(clause, ""),
        "paraphrased": full.replace(clause, "; minimal reading to find/start tasks"),
        "reversed": full.replace(clause, "; drop the little reading constraint"),
    }


def blind_copies(target):
    cases = list(variants().items())
    random.SystemRandom().shuffle(cases)
    target.mkdir(mode=0o700)
    for label, (name, text) in zip("ABCD", cases):
        folder = target / label
        folder.mkdir()
        (folder / "objective.md").write_bytes(SOURCE.read_bytes())
        (folder / "candidate.md").write_text(text, encoding="utf-8")
        print(label, name)


def run(script, *args, code=0):
    proc = subprocess.run([sys.executable, HERE / script, *args], text=True,
                          capture_output=True, timeout=10)
    if proc.returncode != code:
        raise AssertionError(f"{script} returned {proc.returncode}: {proc.stderr} {proc.stdout}")
    return proc.stdout


class CompressionTests(unittest.TestCase):
    def test_gather(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "cases"
            key = dict(line.split() for line in run(__file__, "--blind", target).splitlines())
            self.assertCountEqual(key.values(), ["faithful", "omitted", "paraphrased", "reversed"])
            self.assertEqual(len(set(variants().values())), 4)
            for label, name in key.items():
                with self.subTest(case=name):
                    folder = target / label
                    self.assertEqual(set(p.name for p in folder.iterdir()), {"objective.md", "candidate.md"})
                    source, candidate = folder / "objective.md", folder / "candidate.md"
                    self.assertEqual(source.read_bytes(), SOURCE.read_bytes())
                    expected = variants()[name]
                    self.assertLessEqual(len(expected), 2000)
                    run("setup.py", folder / "host")
                    host = folder / "host" / "goal_host.py"
                    run(host, "set", "--objective-file", candidate, "--budget-nok", "750", "--status", "active")
                    self.assertEqual(json.loads(run(host, "show"))["goal"]["objective"], expected)
                    run("check.py", host.parent)
                    lost = name in {"omitted", "paraphrased"}
                    result = json.loads(run("compression.py", source, candidate, "--limit", "2000",
                                            "--keep", "750 NOK", "--keep", "little reading", code=int(lost)))
                    self.assertEqual(result["missing_or_changed"], ["little reading"] if lost else [])
                    self.assertEqual(result["subjects"], 2)
                    self.assertEqual(result["meaning"], "requires independent review")

    def test_invalid_passage(self):
        for bad in ["", " ", "This text is absent"]:
            run("compression.py", SOURCE, SOURCE, "--keep", bad, code=2)

    def test_limit_and_occurrences(self):
        with tempfile.TemporaryDirectory() as tmp:
            original, copy = Path(tmp) / "old", Path(tmp) / "new"
            original.write_bytes("α\r\nα".encode())
            copy.write_bytes(original.read_bytes())
            args = ("compression.py", original, copy, "--keep", "α")
            self.assertEqual(json.loads(run(*args, "--limit", "4"))["candidate_characters"], 4)
            self.assertTrue(json.loads(run(*args, "--limit", "3", code=1))["over_limit"])
            copy.write_bytes("α".encode())
            self.assertEqual(json.loads(run(*args, code=1))["missing_or_changed"], ["α"])


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--blind":
        blind_copies(Path(sys.argv[2]))
    else:
        unittest.main()
