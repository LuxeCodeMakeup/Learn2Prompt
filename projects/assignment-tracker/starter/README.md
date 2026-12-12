# Assignment tracker · Starter

Սկսեք այս տարբերակից, եթե ուզում եք ինքնուրույն ավելացնել կարգավիճակի փոփոխությունը։ Starter-ն արդեն գրանցում է առաջադրանքի վերնագիրն ու պատասխանատուին։ Յուրաքանչյուր նոր առաջադրանք ստանում է `todo` կարգավիճակ։ Հաջորդ գործարկման ժամանակ `list` հրամանը կարդում է պահպանված տվյալները։

## Setup and run

1. Open a POSIX shell in `assignment-tracker/starter`. Check Python 3.9+ and SQLite.

   ```sh
   python3 --version
   python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
   ```

2. Create a fresh local database and list both tasks.

   ```sh
   db="$(mktemp -d)/team.sqlite3"
   python3 tracker.py --db "$db" add "Calibrate force sensor" --owner Ani
   python3 tracker.py --db "$db" add "Review calibration notes" --owner Aram
   python3 tracker.py --db "$db" list
   ```

   Expected rows, in ID order:

   ```text
   ID	Owner	Status	Title
   1	Ani	todo	Calibrate force sensor
   2	Aram	todo	Review calibration notes
   ```

3. Run the four command-line tests.

   ```sh
   python3 -m unittest discover -s tests -v
   ```

## Extension points

`parse_args()`-ում սահմանված են հրամանները։ `run()`-ում կատարվում են տվյալների գործողությունները։ Եթե ցանկանում եք ավելացնել `status` հրամանը, օգտագործեք առաջադրանքի `id`-ն։ Ստուգեք այն դեպքը, երբ նույն մասնակիցն ունի երկու առաջադրանք։

[Entry point](tracker.py) · [Tests](tests/test_tracker.py) · [Complete tracker](../solution/README.md)
