"""Run me when: you change test-levels.toml or the hosted workflow.

Check that the full level of test-levels.toml matches the commands of the hosted
workflow. Use only the standard library. Do not import the runner.

Known differences between the workflow and the full level:

1. A workflow command that starts with a `ci_only` prefix runs only in hosted CI.
   The full level does not run it.
2. The workflow has two jobs that both run some commands. The full level runs each
   command one time, so the comparison uses a set.
3. The order of the commands differs. The comparison ignores the order.
"""

import copy
import glob
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECLARATION = ROOT / "test-levels.toml"

RUN_LINE = re.compile(r"^\s*(?:-\s+)?run:\s*(?P<command>\S.*?)\s*$")


def load_declaration(path=DECLARATION):
    with open(path, "rb") as handle:
        return tomllib.load(handle)


def workflow_commands(text):
    """Return the one-line `run:` commands of a workflow, in order."""
    commands = []
    for line in text.splitlines():
        match = RUN_LINE.match(line)
        if match:
            commands.append(match.group("command"))
    return commands


def compare(workflow, full, ci_only):
    """Return (new, removed). `new` is in the workflow only. `removed` is in the level only."""
    hosted = {c for c in workflow if not any(c.startswith(p) for p in ci_only)}
    declared = set(full)
    return sorted(hosted - declared), sorted(declared - hosted)


class DeclarationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.declaration = load_declaration()
        cls.full = cls.declaration["levels"]["full"]

    def test_schema_and_keys(self):
        self.assertEqual(self.declaration["schema_version"], 1)
        self.assertIs(self.full["exclusive"], True)
        self.assertTrue(self.full["commands"])
        for key in ("ci_workflow", "ci_only", "ids", "timeout_minutes"):
            self.assertIn(key, self.full)
        self.assertGreaterEqual(self.full["timeout_minutes"], 30)

    def test_workflow_matches_full_level(self):
        text = (ROOT / self.full["ci_workflow"]).read_text(encoding="utf-8")
        new, removed = compare(
            workflow_commands(text), self.full["commands"], self.full["ci_only"]
        )
        self.assertEqual(new, [], "workflow commands missing from the full level")
        self.assertEqual(removed, [], "full level commands missing from the workflow")

    def test_ci_only_prefix_is_used(self):
        text = (ROOT / self.full["ci_workflow"]).read_text(encoding="utf-8")
        commands = workflow_commands(text)
        for prefix in self.full["ci_only"]:
            self.assertTrue(any(c.startswith(prefix) for c in commands), prefix)
            self.assertFalse(any(c.startswith(prefix) for c in self.full["commands"]), prefix)

    def test_escalate_paths_exist(self):
        rules = self.declaration["escalate"]
        self.assertTrue(rules)
        for rule in rules:
            self.assertTrue(rule["reason"])
            self.assertIn(rule["level"], ("regression", "full"))
            for pattern in rule["paths"]:
                matches = glob.glob(str(ROOT / pattern), recursive=True)
                self.assertTrue(matches, f"no file matches {pattern}")


class CompareTests(unittest.TestCase):
    """Test the comparison with changed copies of the workflow commands in memory."""

    @classmethod
    def setUpClass(cls):
        declaration = load_declaration()
        cls.full = declaration["levels"]["full"]
        text = (ROOT / cls.full["ci_workflow"]).read_text(encoding="utf-8")
        cls.workflow = workflow_commands(text)

    def run_compare(self, workflow):
        return compare(workflow, self.full["commands"], self.full["ci_only"])

    def test_unchanged_copy_matches(self):
        self.assertEqual(self.run_compare(copy.deepcopy(self.workflow)), ([], []))

    def test_changed_command(self):
        changed = [
            "python3 scripts/check_context.py --extra" if c == "python3 scripts/check_context.py" else c
            for c in self.workflow
        ]
        new, removed = self.run_compare(changed)
        self.assertEqual(new, ["python3 scripts/check_context.py --extra"])
        self.assertEqual(removed, ["python3 scripts/check_context.py"])

    def test_new_command(self):
        new, removed = self.run_compare(self.workflow + ["python3 scripts/new_check.py"])
        self.assertEqual(new, ["python3 scripts/new_check.py"])
        self.assertEqual(removed, [])

    def test_removed_command(self):
        kept = [c for c in self.workflow if c != "bash scripts/test_docker.sh"]
        new, removed = self.run_compare(kept)
        self.assertEqual(new, [])
        self.assertEqual(removed, ["bash scripts/test_docker.sh"])

    def test_ci_only_command_is_ignored(self):
        new, removed = self.run_compare(self.workflow + ['python3 scripts/secret_guard.py --range "A..B"'])
        self.assertEqual((new, removed), ([], []))


if __name__ == "__main__":
    unittest.main()
