"""Track tasks for Ani and Aram in a local SQLite database."""

import argparse
import csv
import sqlite3
import sys
from contextlib import closing


def title(value):
    value = value.strip()
    if not value:
        raise argparse.ArgumentTypeError("title cannot be blank")
    return value


def database_file(value):
    if not value.strip() or value == ":memory:":
        raise argparse.ArgumentTypeError("choose a persistent SQLite file")
    return value


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=database_file, default="tracker.sqlite3",
                        help="SQLite file (default: %(default)s)")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="create a task in todo")
    add.add_argument("title", type=title)
    add.add_argument("--owner", choices=("Ani", "Aram"), required=True)

    commands.add_parser("list", help="list tasks in ID order")

    status = commands.add_parser("status", help="change one task's status")
    status.add_argument("id", type=int)
    status.add_argument("state", choices=("todo", "doing", "done"))
    return parser.parse_args()


def run(db, args):
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            owner TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'todo'
        )
    """)
    if args.command == "add":
        result = db.execute(
            "INSERT INTO tasks (title, owner) VALUES (?, ?)", (args.title, args.owner)
        )
        print(f"Added task {result.lastrowid}")
    elif args.command == "list":
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(("ID", "Owner", "Status", "Title"))
        writer.writerows(db.execute("SELECT id, owner, status, title FROM tasks ORDER BY id"))
    elif args.command == "status":
        result = db.execute(
            "UPDATE tasks SET status = ? WHERE id = ?", (args.state, args.id)
        )
        if result.rowcount == 0:
            raise ValueError(f"unknown task ID {args.id}")
        print(f"Task {args.id} is now {args.state}")


def main():
    args = parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db, db:
            run(db, args)
    except (sqlite3.Error, ValueError, OverflowError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
