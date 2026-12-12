# Two-person task tracker

Ani and Aram can share one task list by running the CLI against the same local SQLite file.

## Setup

Use Python 3.12 with its standard library. No package installation is needed.
From the folder containing `tracker.py`, run

```sh
python3 --version
python3 tracker.py --help
```

Put `--db PATH` before the command. SQLite creates the file on first use in an
existing directory. If you omit `--db`, the CLI uses `tracker.sqlite3` in the
current directory. The reviewed version rejects blank paths and `:memory:`
because the tracker requires a persistent file with a usable name.

## Try it

Start with a new `demo.sqlite3` file. Quote titles that contain spaces.

```sh
python3 tracker.py --db demo.sqlite3 add "Write the guide" --owner Ani
python3 tracker.py --db demo.sqlite3 add "Review examples" --owner Aram
python3 tracker.py --db demo.sqlite3 list
python3 tracker.py --db demo.sqlite3 status 1 doing
python3 tracker.py --db demo.sqlite3 list
```

The last command prints tab-separated rows in ID order.

```text
ID	Owner	Status	Title
1	Ani	doing	Write the guide
2	Aram	todo	Review examples
```

New tasks start in `todo`. Use the ID from `list` to set a task to `todo`,
`doing` or `done`. Owners must be spelled `Ani` or `Aram`. A blank title,
an invalid owner or status, or an unknown task ID produces an error on
standard error and a nonzero exit code.

## Run the tests

```sh
python3 -B -m unittest discover -s tests -v
```

Each test runs the CLI in separate processes using a temporary database.
