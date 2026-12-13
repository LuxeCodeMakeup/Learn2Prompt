# Read the row the test skipped

**Predict first.** Hide the row for task 1. Can you decide whether the change was limited to task 2?

![Both output rows compared with their expected statuses](06-tracker.svg)

**Figure 1.** Project A · Original illustration of the temporary faulty tracker. Both tasks belong to Ani.

1. **Read the selected row.** Երկրորդ առաջադրանքի սկզբնական վիճակը `todo` է։ Հրամանից հետո իրական և ակնկալվող արժեքներն էլ `done` են։ Այդ տողը բավարարում է առաջին ստուգման պայմանին։
2. **Uncover the first row.** Առաջին առաջադրանքի համար սպասում էինք `todo`։ Ստացել ենք `done`։ Համեմատեք տողերի պատասխանատուներին։ Երկուսն էլ Անիի առաջադրանքներն են։
3. **Test a competing explanation.** Հնարավոր է՝ ծրագիրը փոխում է բոլոր տողերը։ Հնարավոր է նաև՝ փոխում է միայն Անիի տողերը։ Երկու ենթադրությունն էլ համապատասխանում են այս նկարին։

**Next test.** Add a third task owned by Aram. Predict its status after `status 2 done` under each explanation.

**Answer** — All rows selected → `done`. Only Ani’s rows selected → `todo`.

Արամի տողը թույլ է տալիս տարբերել երկու վարկածները։ Եթե երրորդ տողը մնա `todo`, պետք է նաև կարդալ `WHERE` պայմանը։ Այն ցույց կտա՝ ինչու են փոխվել հենց առաջին երկու տողերը։

[Faulty selection](../../projects/assignment-tracker/evidence/owner-wide-update.patch) · [Two-row test](../../projects/assignment-tracker/solution/tests/test_tracker.py) · [Guided exercise](../../exercises/06-G.md)
