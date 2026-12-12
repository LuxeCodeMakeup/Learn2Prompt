# Trace one claim through the tracker

**Claim under review** — “Changing task 2 leaves task 1 untouched.”

Անին միաժամանակ ունի երկու բաց առաջադրանք։ Եթե ծրագրի թարմացման պայմանում սխալմամբ օգտագործվի միայն մասնակցի անունը, երկու առաջադրանքն էլ կփոխվեն։ Այդ սխալը նկատելու համար երկուսն էլ պետք է ներառել ստուգման մեջ։

| Task | Before | Requested action | Expected after |
|---|---|---|---|
| 1 · Calibrate · Ani | todo | None | todo |
| 2 · Plot · Ani | todo | Set task 2 to done | done |

**Prediction.** Suppose both tasks are now done. Would a test that checks only task 2 detect the error?

**Inspect the actual assertion.** The following excerpt checks the ordered list of persisted rows in Project A.

```python
self.assertEqual(self.tasks(), [
    ["1", "Ani", "todo", "Calibrate"],
    ["2", "Ani", "done", "Plot"],
])
```

**Answer.** Միայն երկրորդ տողը ստուգող պայմանը կկատարվեր։ Ամբողջ ցուցակը ստուգելիս առաջին տողը կտարբերվի սպասվածից։ Եթե agent-ը կարող է միայն կարդալ ֆայլը, նա տեսնում է այս պայմանը։ Եթե նա նաև գործարկի թեստը, կունենա լրացուցիչ ապացույց՝ պայմանը կատարվե՞ց տվյալ ծրագրով։

## Three different evidence notes

| Action actually taken | A defensible note |
|---|---|
| Read the test | “The assertion expects task 1 to remain in todo.” |
| Run the named test | “One named test ran and passed on this copy.” |
| Run the controlled faulty copy | “With the owner-wide update, task 1 also became done and the two-row assertion failed.” |

Վերջին դիտարկումը ստացվել է սխալ տարբերակով առանձին փորձի ժամանակ։ Այն օգնում է հասկանալ, թե որ սխալն է թեստն ի վիճակի հայտնաբերել։ Առաջադրանք ստեղծելու կամ մասնակցին փոխելու վարքագծերի համար հարկավոր են այլ փորձեր։ [Recorded failure and fix](../../projects/assignment-tracker/evidence/verification.md)
