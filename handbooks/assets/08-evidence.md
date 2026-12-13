# Audit the handoff before sending it

**Review target** — Two fresh local copies. The checks below followed the project READMEs in a POSIX shell with Python 3.12.14. The input measurements and tasks are synthetic.

| What the reviewer opened | Observed evidence | Limit of this check |
|---|---|---|
| [Tracker README](../../projects/assignment-tracker/README.md) | SQLite 3.53.1. Starter 4/4, solution 8/8. Ani has 1 task, Aram has 2. | One machine, one local file. |
| [Analysis README](../../projects/materials-analysis/README.md) | Starter 4/4, solution 7/7. New report has 6 positions and 5 pairs. | This interpreter and dependency set. |
| [Generated table reference](../../projects/materials-analysis/report/comparison.csv) | New CSV agrees at 2 mm (−30 MPa) and 4 mm (no difference calculated). | Agreement on synthetic examples. |

## Find the stale result

**Illustrative AI handoff**

> I reran the analysis and saw the chart in `report/stress.png`. The report is ready. The latest command printed `error: output already exists: my-report`.

**Predict first.** Which file proves that the latest command produced a new report?

**Answer** — Neither path proves it. The latest command failed. Keep the old report and generate a new one under a fresh name.

**Replay the check.** Use Worked Example 1 after its first successful run. Run the first pair separately. If `second-report` exists already, choose another unused name for both later commands.

```sh
.venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
printf 'Exit %s\n' "$?"
```

```sh
.venv/bin/python -m solution.analysis data/synthetic_stress.csv --out second-report
diff -u my-report/comparison.csv second-report/comparison.csv
printf 'Comparison exit %s\n' "$?"
```

**Observed result** — Existing path, exit 1. New path, exit 0. The file comparison printed no differences and exited with 0.

Առաջին սխալից հետո նոր նկար չի ստեղծվել։ Երկրորդ փորձի նոր պանակը և դրանում պահված աղյուսակը ցույց են տալիս, թե ինչ ստացվեց հաջորդ գործարկման ժամանակ։ Երկու աղյուսակների համընկնումը հաստատում է միայն դրանց բովանդակության համընկնումը։ Նոր պատկերը և մեկնաբանությունը ստուգեք առանձին։

## Keep the record useful

Record the version, command, observed result, pending check and next reviewer. Remove personal paths and any sensitive values before sharing logs.

[Lesson](../../modules/08-shipping/README.md) · [Exercise](../../exercises/08-G.md) · [Source register · SHIP-06, SHIP-07, SHIP-11](../../SOURCES.md)
