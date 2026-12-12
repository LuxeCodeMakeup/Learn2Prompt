# Sample task snapshot

[Sample tasks](sample_tasks.csv) records the expected final state of the [two-person review](../README.md). The rows are fictional. The tracker reads and writes its SQLite file. To recreate this snapshot, run the review commands against a fresh file.

| Column | Meaning |
|---|---|
| `id` | Positive task identifier assigned on creation. |
| `title` | Task description. |
| `owner` | Current assignee, Ani or Aram. |
| `status` | Current state, one of `todo`, `doing` and `done`. |

Համեմատելիս համադրեք դաշտերը ըստ անունների։ Օրինակ՝ երկրորդ առաջադրանքի `owner` դաշտում պետք է լինի `Aram`, իսկ `status` դաշտում՝ `done`։ Այդ տողը ստուգում է և՛ վերանշանակումը, և՛ կարգավիճակի փոփոխությունը։
