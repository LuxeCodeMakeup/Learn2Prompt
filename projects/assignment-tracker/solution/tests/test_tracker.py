"""Exercise the installed Python interpreter and the tracker's public CLI."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TRACKER = Path(__file__).resolve().parents[1] / "tracker.py"


class TrackerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.database = self.folder / "shared tasks.sqlite3"

    def cli(self, *args, success=True, cwd=None):
        result = subprocess.run(
            [sys.executable, str(TRACKER), "--db", str(self.database), *args],
            cwd=cwd or self.folder, capture_output=True, text=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result

    def tasks(self):
        lines = self.cli("list").stdout.splitlines()
        self.assertEqual(lines[0], "ID\tOwner\tStatus\tTitle")
        return [line.split("\t") for line in lines[1:]]

    def test_empty_list(self):
        self.assertEqual(self.tasks(), [])

    def test_two_directories_share_persisted_tasks(self):
        for owner in ("Ani", "Aram"):
            folder = self.folder / owner
            folder.mkdir()
            self.cli("add", f"{owner}'s measurement", "--owner", owner, cwd=folder)
        self.assertEqual(self.tasks(), [
            ["1", "Ani", "todo", "Ani's measurement"],
            ["2", "Aram", "todo", "Aram's measurement"],
        ])

    def test_bad_input_leaves_tasks_intact(self):
        self.cli("add", "Keep this", "--owner", "Ani")
        for title, owner in [("  ", "Aram"), ("Another", "Nobody")]:
            with self.subTest(title=title, owner=owner):
                self.cli("add", title, "--owner", owner, success=False)
        self.assertEqual(self.tasks(), [["1", "Ani", "todo", "Keep this"]])

    def test_requires_persistent_database(self):
        self.database = ":memory:"
        result = self.cli("list", success=False)
        self.assertIn("persistent SQLite file", result.stderr)

    def test_status_changes_only_selected_task(self):
        self.cli("add", "Calibrate", "--owner", "Ani")
        self.cli("add", "Plot", "--owner", "Ani")
        self.cli("status", "2", "done")
        self.assertEqual(self.tasks(), [
            ["1", "Ani", "todo", "Calibrate"],
            ["2", "Ani", "done", "Plot"],
        ])

    def test_reassign_preserves_status_and_updates_progress(self):
        self.cli("add", "Calibrate", "--owner", "Ani")
        self.cli("add", "Review", "--owner", "Aram")
        self.cli("status", "1", "doing")
        self.cli("status", "2", "done")
        self.cli("assign", "1", "Aram")
        self.assertEqual(self.tasks(), [
            ["1", "Aram", "doing", "Calibrate"], ["2", "Aram", "done", "Review"],
        ])
        self.assertEqual(self.cli("progress").stdout.splitlines(), [
            "Owner\ttodo\tdoing\tdone\ttotal", "Ani\t0\t0\t0\t0",
            "Aram\t0\t1\t1\t2", "Team\t0\t1\t1\t2",
        ])

    def test_empty_progress(self):
        self.assertEqual(self.cli("progress").stdout.splitlines(), [
            "Owner\ttodo\tdoing\tdone\ttotal", "Ani\t0\t0\t0\t0",
            "Aram\t0\t0\t0\t0", "Team\t0\t0\t0\t0",
        ])

    def test_invalid_updates_leave_original_task_intact(self):
        self.cli("add", "Keep this", "--owner", "Aram")
        for args, message in [
            (("assign", "1", "Unknown"), "invalid choice"),
            (("status", "1", "closed"), "invalid choice"),
            (("assign", "2", "Ani"), "task 2 does not exist"),
            (("status", "2", "done"), "task 2 does not exist"),
            (("status", "0", "done"), "positive SQLite integer"),
        ]:
            with self.subTest(args=args):
                result = self.cli(*args, success=False)
                self.assertIn(message, result.stderr)
        self.assertEqual(self.tasks(), [["1", "Aram", "todo", "Keep this"]])
