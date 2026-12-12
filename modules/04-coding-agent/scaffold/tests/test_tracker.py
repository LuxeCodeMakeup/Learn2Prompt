import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


TRACKER = Path(__file__).resolve().parents[1] / "tracker.py"
HEADER = "ID\tOwner\tStatus\tTitle\n"


class TrackerTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "tasks.sqlite3"

    def cli(self, *args, success=True, database=None):
        result = subprocess.run(
            [sys.executable, "-B", str(TRACKER), "--db",
             str(self.db) if database is None else database, *args],
            cwd=self.db.parent,
            text=True,
            capture_output=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertTrue(result.stderr.strip())
        return result.stdout if success else result.stderr

    def test_empty_list(self):
        self.assertEqual(self.cli("list"), HEADER)

    def test_rejects_nonpersistent_database(self):
        for value in (":memory:", "", "   "):
            with self.subTest(database=value):
                message = self.cli("add", "Draft", "--owner", "Ani",
                                   success=False, database=value)
                self.assertIn("persistent SQLite file", message)

    def test_tasks_persist_in_id_order_and_start_in_todo(self):
        self.cli("add", "Write guide", "--owner", "Aram")
        self.cli("add", "Check Ani's examples", "--owner", "Ani")
        self.assertEqual(
            self.cli("list"),
            HEADER + "1\tAram\ttodo\tWrite guide\n2\tAni\ttodo\tCheck Ani's examples\n",
        )

    def test_status_changes_only_the_requested_task_for_one_owner(self):
        self.cli("add", "Draft", "--owner", "Ani")
        self.cli("add", "Review", "--owner", "Ani")
        for state in ("doing", "done", "todo"):
            with self.subTest(state=state):
                self.cli("status", "2", state)
                self.assertEqual(
                    self.cli("list"),
                    HEADER + f"1\tAni\ttodo\tDraft\n2\tAni\t{state}\tReview\n",
                )

    def test_rejected_adds_leave_no_task(self):
        for title, owner in (("", "Ani"), ("   ", "Aram"), ("Draft", "Alex"), ("Draft", "ani")):
            with self.subTest(title=title, owner=owner):
                self.cli("add", title, "--owner", owner, success=False)
        self.assertEqual(self.cli("list"), HEADER)

    def test_unknown_id_does_not_change_existing_task(self):
        self.cli("add", "Draft", "--owner", "Aram")
        self.cli("status", "99", "done", success=False)
        self.assertEqual(self.cli("list"), HEADER + "1\tAram\ttodo\tDraft\n")

    def test_invalid_states_leave_task_unchanged(self):
        self.cli("add", "Draft", "--owner", "Ani")
        for state in ("blocked", "DONE", "Doing", "Todo"):
            with self.subTest(state=state):
                self.cli("status", "1", state, success=False)
        self.assertEqual(self.cli("list"), HEADER + "1\tAni\ttodo\tDraft\n")
