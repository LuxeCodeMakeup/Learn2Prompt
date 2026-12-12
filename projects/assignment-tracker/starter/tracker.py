"""Track assignments for Ani and Aram in one local SQLite file."""
import argparse
from contextlib import closing
import sqlite3
import sys


OWNERS = ("Ani", "Aram")

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL CHECK (length(trim(title)) > 0),
    owner TEXT NOT NULL CHECK (owner IN ('Ani', 'Aram')),
    status TEXT NOT NULL DEFAULT 'todo' CHECK (status IN ('todo', 'doing', 'done'))
)
"""


def database_file(value):
    if not value.strip() or value == ":memory:":
        raise argparse.ArgumentTypeError("choose a persistent SQLite file")
    return value


def task_title(value):
    title = " ".join(value.split())
    if not title:
        raise argparse.ArgumentTypeError("title must contain text")
    return title


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=database_file, required=True, help="path to the shared SQLite file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="create a task with an initial owner")
    add.add_argument("title", type=task_title)
    add.add_argument("--owner", choices=OWNERS, required=True)
    commands.add_parser("list", help="show all tasks in ID order")
    return parser.parse_args()


def run(db, args):
    if args.command == "add":
        cursor = db.execute(
            "INSERT INTO tasks (title, owner) VALUES (?, ?)", (args.title, args.owner)
        )
        return f"Created task {cursor.lastrowid}."
    lines = ["ID\tOwner\tStatus\tTitle"]
    rows = db.execute("SELECT id, owner, status, title FROM tasks ORDER BY id")
    lines.extend("\t".join(map(str, row)) for row in rows)
    return "\n".join(lines)


def main():
    args = parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db, db:
            db.execute(SCHEMA)
            result = run(db, args)
    except (ValueError, sqlite3.Error) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
