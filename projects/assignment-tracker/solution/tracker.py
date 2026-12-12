"""Track assignments for Ani and Aram in one local SQLite file."""
import argparse
from contextlib import closing
import sqlite3
import sys


OWNERS = ("Ani", "Aram")
STATUSES = ("todo", "doing", "done")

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


def task_id(value):
    number = int(value)
    if not 1 <= number <= 2**63 - 1:
        raise argparse.ArgumentTypeError("task ID must be a positive SQLite integer")
    return number


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=database_file, required=True, help="path to the shared SQLite file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="create a task with an initial owner")
    add.add_argument("title", type=task_title)
    add.add_argument("--owner", choices=OWNERS, required=True)
    commands.add_parser("list", help="show all tasks in ID order")
    assign = commands.add_parser("assign", help="set a task's owner")
    assign.add_argument("id", type=task_id)
    assign.add_argument("owner", choices=OWNERS)
    status = commands.add_parser("status", help="set a task's status")
    status.add_argument("id", type=task_id)
    status.add_argument("status", choices=STATUSES)
    commands.add_parser("progress", help="show each owner's and the team's task counts")
    return parser.parse_args()


def progress(db):
    counts = {owner: dict.fromkeys(STATUSES, 0) for owner in OWNERS}
    for owner, status, count in db.execute(
        "SELECT owner, status, COUNT(*) FROM tasks GROUP BY owner, status"
    ):
        counts[owner][status] = count
    counts["Team"] = {s: sum(counts[o][s] for o in OWNERS) for s in STATUSES}
    lines = ["Owner\ttodo\tdoing\tdone\ttotal"]
    for owner, values in counts.items():
        row = (owner, *values.values(), sum(values.values()))
        lines.append("\t".join(map(str, row)))
    return "\n".join(lines)


def run(db, args):
    if args.command == "add":
        cursor = db.execute(
            "INSERT INTO tasks (title, owner) VALUES (?, ?)", (args.title, args.owner)
        )
        return f"Created task {cursor.lastrowid}."
    if args.command == "list":
        lines = ["ID\tOwner\tStatus\tTitle"]
        rows = db.execute("SELECT id, owner, status, title FROM tasks ORDER BY id")
        lines.extend("\t".join(map(str, row)) for row in rows)
        return "\n".join(lines)
    if args.command == "progress":
        return progress(db)
    if args.command == "assign":
        cursor = db.execute("UPDATE tasks SET owner = ? WHERE id = ?", (args.owner, args.id))
    else:
        cursor = db.execute("UPDATE tasks SET status = ? WHERE id = ?", (args.status, args.id))
    if cursor.rowcount == 0:
        raise ValueError(f"task {args.id} does not exist")
    return f"Updated task {args.id}."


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
