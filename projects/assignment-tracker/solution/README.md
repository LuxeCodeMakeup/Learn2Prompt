# Assignment tracker · Complete tracker

## Setup and run

1. Open a POSIX shell in `assignment-tracker/solution`. Check Python 3.9+ and SQLite.

   ```sh
   python3 --version
   python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
   ```

2. Create a fresh database. Assign Ani’s first task to Aram.

   ```sh
   db="$(mktemp -d)/team.sqlite3"
   python3 tracker.py --db "$db" add "Check force units" --owner Ani
   python3 tracker.py --db "$db" assign 1 Aram
   python3 tracker.py --db "$db" status 1 done
   python3 tracker.py --db "$db" list
   python3 tracker.py --db "$db" progress
   ```

   Ակնկալվող արդյունքը մեկ առաջադրանք է՝ `1`, `Aram`, `done`, `Check force units`։ `Team` տողում ավարտված առաջադրանքների քանակը և ընդհանուր քանակը երկուսն էլ 1 են։

3. Run the eight command-line tests.

   ```sh
   python3 -m unittest discover -s tests -v
   ```

## Command reference

| Command after `--db PATH` | Effect |
|---|---|
| `add TITLE --owner NAME` | Create a numbered task in `todo`. |
| `list` | Show ID, owner, status and title in ID order. |
| `assign ID NAME` | Set the owner to `Ani` or `Aram`. |
| `status ID STATE` | Set the state to `todo`, `doing` or `done`. Any of these states can follow any other. |
| `progress` | Count tasks by state for each owner and for the team. Include owners with zero tasks. |

## Handoff

Երկու մասնակիցներն էլ `--db`-ին տալիս են նույն տեղային ֆայլի ամբողջական ուղին։ Այսպիսով նրանք կարող են աշխատել տարբեր պանակներից։ Սխալ նույնացուցիչ ստանալու դեպքում ծրագիրը ցուցադրում է հաղորդագրություն և ավարտվում է սխալի կոդով։ Կանչեք `list` հրամանը, ստուգեք նույնացուցիչը և կրկնեք գործողությունը։

[Entry point](tracker.py) · [Tests](tests/test_tracker.py) · [Two-person review](../README.md)
