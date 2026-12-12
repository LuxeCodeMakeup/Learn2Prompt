# Spot an unrelated edit in a diff

**Review target** — Accept `DONE` as `done` for the `status` command in a disposable copy of Project A. Keep the owner rules intact.

**Predict first.** Which added line could make an invalid owner pass? What input would reveal the change?

**Illustrative AI patch** · Selected lines from two separate locations

```diff
-    add.add_argument("--owner", choices=OWNERS, required=True)
+    add.add_argument("--owner", type=str.title, choices=OWNERS, required=True)

-    status.add_argument("status", choices=STATUSES)
+    status.add_argument("status", type=str.lower, choices=STATUSES)
```

**Answer.** Առաջին փոփոխությունը `ani` մուտքը կդարձնի `Ani`։ Հետևաբար նախկինում մերժվող անունը կընդունվի։ Երկրորդ փոփոխությունը կարգավիճակն է դարձնում փոքրատառ։ Հանձնարարության համար բավարար է հենց երկրորդ փոփոխությունը։

## Probe the boundary

Use an empty temporary database in the copied solution folder. Run the last command separately because rejection is expected.

```sh
db="$(mktemp -d)/review.sqlite3"
python3 tracker.py --db "$db" add "Review notes" --owner Ani
python3 tracker.py --db "$db" status 1 DONE
python3 tracker.py --db "$db" list
```

```sh
python3 tracker.py --db "$db" add "Unexpected" --owner ani
```

| Input | Original solution | Requested change | Illustrative patch |
|---|---|---|---|
| `status 1 DONE` | Reject | Store `done` | Store `done` |
| `add … --owner ani` | Reject | Reject | Accept as Ani |

**Review note** — “Remove the owner conversion. Keep the status conversion. Show the exit code for the lowercase owner and list the rows again.”

Վերջին ստուգման համար կրկնեք `list` հրամանը։ Ճիշտ տարբերակում միակ գրառումը մնում է `1 / Ani / done / Review notes`։ Այս ստուգումը պաշտպանում է նախորդ վարքագիծը նաև այն դեպքում, երբ սովորական մեծատառ կարգավիճակի թեստն անցել է։

[Original implementation](../../projects/assignment-tracker/solution/tracker.py)
