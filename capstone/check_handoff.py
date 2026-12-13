"""Check Project A through both CLIs with two fictional tasks of the same name."""
import argparse
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def check(project, db):
    starter = project / "starter/tracker.py"
    complete = project / "solution/tracker.py"

    def call(program, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-B", str(program), "--db", str(db), *args],
            capture_output=True, text=True,
        )
        if result.returncode != code:
            raise RuntimeError(f"{args}: expected exit {code}, got {result.returncode}: "
                               f"{result.stderr.strip()}")
        return result

    def tasks(program):
        return call(program, "list").stdout.splitlines()

    header = "ID\tOwner\tStatus\tTitle"
    title = "Review notes"
    second = f"2\tAni\ttodo\t{title}"
    final = [header, f"1\tAram\tdone\t{title}", second]
    totals = ["Owner\ttodo\tdoing\tdone\ttotal", "Ani\t1\t0\t0\t1",
              "Aram\t0\t0\t1\t1", "Team\t1\t0\t1\t2"]

    for _ in range(2):
        call(starter, "add", title, "--owner", "Ani")
    created = tasks(complete)
    call(complete, "status", "1", "doing")
    active = tasks(complete)
    call(complete, "assign", "1", "Aram")
    reassigned = tasks(complete)
    call(complete, "status", "1", "done")
    finished = tasks(complete)
    report = call(complete, "progress").stdout.splitlines()
    rejected = call(complete, "status", "1", "closed", code=2)
    readback = tasks(starter)

    print("Fictional tasks after handoff", *finished, *report, sep="\n")
    print(f"closed: exit {rejected.returncode}")
    checks = {
        "R1 new tasks": created == [header, f"1\tAni\ttodo\t{title}", second],
        "R2 start": active == [header, f"1\tAni\tdoing\t{title}", second],
        "R2 reassign": reassigned == [header, f"1\tAram\tdoing\t{title}", second],
        "R3 final list": finished == final,
        "R4 team only": report[-1:] == totals[-1:],
        "R4 all counts": report == totals,
        "R5 invalid state": "invalid choice" in rejected.stderr and readback == finished,
    }
    for label, passed in checks.items():
        print("PASS" if passed else "FAIL", label)
    return all(checks.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="folder containing starter/ and solution/")
    args = parser.parse_args()
    with TemporaryDirectory() as folder:
        return 0 if check(args.project, Path(folder) / "team.sqlite3") else 1


if __name__ == "__main__":
    sys.exit(main())
