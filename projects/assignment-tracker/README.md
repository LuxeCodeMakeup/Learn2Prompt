# Project A · Two-person assignment tracker

Ani-ն գրանցում է աշխատանքի հաջորդ քայլը։ Aram-ը բացում է նույն ցուցակը, ստանձնում է առաջադրանքը և փոխում դրա կարգավիճակը։ Երկուսն էլ տեսնում են՝ քանի առաջադրանք կա յուրաքանչյուր մասնակցի մոտ, և քանիսն են արդեն ավարտվել։

| Edition | Commands | Review |
|---|---|---|
| Starter | `add`, `list` | [Setup and tests](starter/README.md) |
| Complete tracker | `add`, `list`, `assign`, `status`, `progress` | [Setup and tests](solution/README.md) |

## Local execution model

SQLite-ը տվյալները պահում է ֆայլում։ Երկու մասնակիցները նույն համակարգչում աշխատում են նույն ֆայլի հետ։ `--db`-ից հետո երկուսն էլ տալիս են այդ ֆայլի ամբողջական ուղին։ Ֆայլն առաջին անգամ ստեղծվում է ինքնաշխատ։ Պանակը պետք է արդեն գոյություն ունենա և հասանելի լինի գրելու համար։

`owner` դաշտը ցույց է տալիս առաջադրանքի պատասխանատուին։ Յուրաքանչյուր ոք, ով կարող է գրել տվյալների ֆայլում, կարող է փոխել երկու մասնակիցների առաջադրանքները։ Ծրագիրն աշխատում է տեղային՝ առանց սերվերի կամ օգտահաշիվների։ Starter-ից ամբողջական տարբերակին անցնելիս կարող եք օգտագործել նույն տվյալների ֆայլը։

## Run the two-person review

1. Start in the `assignment-tracker` directory. Use Python 3.9+ with `sqlite3`. The commands below use a POSIX shell. The tracker uses the Python standard library.

   ```sh
   python3 --version
   python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
   ```

2. Create a fresh review directory. Keep the shell open for the remaining steps. Ani creates the first two tasks.

   ```sh
   review_dir=$(mktemp -d)
   db="$review_dir/team.sqlite3"
   python3 solution/tracker.py --db "$db" add "Calibrate force sensor" --owner Ani
   python3 solution/tracker.py --db "$db" add "Review calibration notes" --owner Ani
   ```

3. Ani starts task 1. Aram takes task 2, completes it, and creates task 3.

   ```sh
   python3 solution/tracker.py --db "$db" status 1 doing
   python3 solution/tracker.py --db "$db" assign 2 Aram
   python3 solution/tracker.py --db "$db" status 2 done
   python3 solution/tracker.py --db "$db" add "Plot residuals" --owner Aram
   ```

4. Read the shared state in two new processes. Compare the task fields with the [sample snapshot](data/sample_tasks.csv).

   ```sh
   python3 solution/tracker.py --db "$db" list
   python3 solution/tracker.py --db "$db" progress
   ```

   | Owner | todo | doing | done | total |
   |---|---:|---:|---:|---:|
   | Ani | 0 | 1 | 0 | 1 |
   | Aram | 1 | 0 | 1 | 2 |
   | Team | 1 | 1 | 1 | 3 |

5. Run both test suites. Each test uses a temporary database.

   ```sh
   python3 -m unittest discover -s starter/tests -v
   python3 -m unittest discover -s solution/tests -v
   ```

## Review evidence

[Sample data notes](data/README.md) · [Build prompts, failure and fix](prompt-trace.md) · [Clean-run results](evidence/verification.md)
