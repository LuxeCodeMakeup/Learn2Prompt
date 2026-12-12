# Working on the tracker

- Read `README.md` and `tests/test_tracker.py` before editing the CLI.
- Keep the program runnable with Python 3.12 and the standard library. Use
  `argparse` for commands and parameterized SQLite queries for user input.
- Preserve the documented commands, case-sensitive owner and status values,
  tab-separated list format and exit behavior when making unrelated changes.
- Update tasks by ID. Keep the test where the same owner has two tasks.
- Exercise changes through the CLI in separate processes with temporary
  databases. Never run tests against a user's task file.
- Run `python3 -B -m unittest discover -s tests -v` from this directory.
  Document changed behavior and report the commands and results.
- Keep local databases, SQLite sidecar files and Python caches out of commits.
