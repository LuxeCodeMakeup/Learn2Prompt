# Module 03 · From idea to project brief

**Prerequisite** — [Module 02](../02-prompt-engineering/README.md), basic Python.  
**Study time** — 75 minutes: lesson and examples 30, guided exercise 15, independent exercise 20, quiz and recap 10.  
**Deliverable** — [One-page tracker brief](brief.md)

## Learning objectives

- Identify the users, their decision and the handoff that the first version must support.
- Turn a vague preference into an observable requirement.
- Define the first useful version, file map, deferred feature and definition of done.
- Prompt an agent to expose assumptions, then evaluate its brief against actual project behavior.

## 1. Find the handoff

“Build a tracker for me and my teammate.” Անին սա կարող էր ասել թե՛ նույն համակարգչով աշխատող Արամին, թե՛ մեկ այլ քաղաքում գտնվող թիմակցին։ Երկու դեպքում էլ գրառումը պետք է պահպանվի։ Փոխվում է այն ճանապարհը, որով երկրորդ մասնակիցը հասնում է նույն գրառմանը։

**Project brief**-ը նախագծի կարճ նկարագրությունն է, որը թիմն օգտագործում է որոշելու համար՝ ինչ կառուցել և ինչպես ընդունել արդյունքը։ **Workflow**-ն օգտատիրոջ քայլերի հաջորդականությունն է։ **Handoff**-ն այն պահն է, երբ մի մասնակցի թողած տեղեկությունը թույլ է տալիս մյուսին շարունակել աշխատանքը։

1. **Name the decision.** Գրեք՝ Արամն ի՞նչ պետք է իմանա իր հերթափոխի սկզբում։ «Ո՞ր առաջադրանքն եմ ստանձնել» հարցը որոշում է, որ գրառմանը պետք են վերնագիր և պատասխանատու։
2. **Clarify the setting.** Հարցրեք՝ թիմակիցներն օգտվելո՞ւ են նույն համակարգչից։ Պատասխանը որոշում է՝ առաջին տարբերակի համար մեկ տեղային ֆայլը բավարար է արդյոք։
3. **Walk one task through the handoff.** Անին ստեղծում է գրառումը։ Արամը ստանձնում է այն։ Նրանք փոխում են նույն առաջադրանքի կարգավիճակը։ Ուստի վերնագրից բացի պետք է կայուն ID՝ նույն գրառումը գտնելու համար։
4. **Separate the decision from the guess.** Գրեք՝ որ պայմանն է հաստատել պատվիրատուն, և որը դեռ ենթադրություն է։ Այս դասի ուսումնական սցենարում ընդունում ենք մեկ ընդհանուր լաբորատոր համակարգչի պայմանը։

## Worked example 1 · Bound the first useful version

**Predict first.** Ani and Aram each run the tracker against a different empty database. Both create task 1. Will changing Ani's task update Aram's list? Which detail must the brief specify?

**Answer.** ID-ն եզակի է տվյալ ֆայլի ներսում։ Երկու տարբեր ֆայլերում կարող է լինել 1 համարով երկու տարբեր առաջադրանք։ Brief-ում պետք է նշել, թե որ ֆայլն են երկու մասնակիցները բացելու։ SQLite կապն աշխատում է կանչում նշված ֆայլի հետ։ [Source register · DB-01](../../SOURCES.md)

**Vague prompt**

```text
Build a tracker for me and my teammate. Write a project brief.
```

**Illustrative flawed AI response**

> Build an easy-to-use web dashboard with individual logins, email reminders and live sync. Done when both teammates can use it.

Այս պատասխանից պարզ չէ, թե Անին ինչ տեղեկություն է հանձնելու Արամին։ Ավելացված գործառույթներից ոչ մեկի կարիքը պատվիրատուն չի հաստատել։ «Can use it» ձևակերպումը չի ասում, թե ստուգողը որ գործողությունը պետք է փորձի։

**Revised prompt**

```text
Write a one-page project brief for Ani and Aram. Their confirmed setting is
one lab computer and one persistent local SQLite file. Trace one task from
creation to handoff to completion. Cover users, the first useful version,
observable requirements, file roles, definition of done and one deferred
feature with a concrete reason to revisit it. Name the expected output of
each acceptance check. Keep unconfirmed needs separate. Do not implement.
```

**Check the revised result.** Կարդացեք պատրաստի brief-ը։ R2-ը կապում է պատասխանատուի փոփոխությունը նույն ID-ի հետ։ R3-ը ասում է, թե թիմակիցը որտեղ կտեսնի արդյունքը։ Հեռավար հասանելիության համար նշված է վերանայման պայման։ Եթե սևագրում մնացել է նոր գործառույթ առանց օգտատիրոջ կարիքի կամ ստուգման, պարզեք դրա անհրաժեշտությունը նախքան առաջին տարբերակում ներառելը։ [Worked brief](brief.md)

## Worked example 2 · Turn “easy to use” into a check

**Requirement**-ը պահանջ է՝ ինչ պետք է անի համակարգը։ **Acceptance check**-ը գործողություն է, որի տեսանելի արդյունքով կարելի է որոշել՝ պահանջը կատարվե՞ց։ «Հեշտ է օգտագործել» նախադասությունից տարբեր ընթերցողներ կարող են տարբեր արդյունք ակնկալել։ Անին այս սցենարի համար ընտրում է կոնկրետ կարիք․ «Հանձնման պահին մեկ հրամանով տեսնեմ՝ ով ինչ է ստանձնել»։ [NASA · Verifiability/Testability](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/)

**Predict first.** Suppose a list shows only `1 / Review notes`. Can Aram tell who owns it or whether work has started?

**Answer.** Նույն տողը կարող է վերաբերել տարբեր պատասխանատուների և տարբեր փուլերի։ R3-ի ստուգումն անցնելու համար տողը պետք է ցույց տա նաև պատասխանատուին և կարգավիճակը։

**Run the acceptance check.** Use one POSIX shell from the course root. The temporary directory gives the example a fresh database.

```sh
tracker=projects/assignment-tracker/solution/tracker.py
db="$(mktemp -d)/team.sqlite3"
python3 "$tracker" --db "$db" add "Review notes" --owner Ani
python3 "$tracker" --db "$db" add "Plot residuals" --owner Ani
python3 "$tracker" --db "$db" status 1 doing
python3 "$tracker" --db "$db" assign 1 Aram
python3 "$tracker" --db "$db" list
```

**Expected rows at handoff**

```text
ID	Owner	Status	Title
1	Aram	doing	Review notes
2	Ani	todo	Plot residuals
```

**Finish and verify**

```sh
python3 "$tracker" --db "$db" status 1 done
python3 "$tracker" --db "$db" progress
```

**Expected team row** — `Team   1   0   1   2` in column order `todo, doing, done, total`.

Եթե ID-ները տարբերվում են օրինակից, ստուգեք՝ արդյոք առաջին հրամանը կատարվել է դատարկ ֆայլի վրա։ Եթե մասնակիցները տեսնում են տարբեր ցուցակներ, համեմատեք նրանց փոխանցած ամբողջական ուղիները։ Այս փորձը ստուգում է հրամանների քանակն ու ելքի բովանդակությունը։ Սկսնակների իրական փորձառությունը գնահատելու համար անհրաժեշտ կլիներ նաև դիտել, թե նրանք ինքնուրույն ինչպես են կատարում այդ քայլերը։

## 2. Write the stopping rule

**Scope**-ը նախագծի տվյալ տարբերակի աշխատանքների սահմանն է։ **Definition of done**-ը տարբերակն ավարտված համարելու պայմանների ամբողջությունն է։ Մեկ պահանջի հաջող ստուգումից հետո դեռ պետք է պարզել՝ թիմակիցը կարո՞ղ է մաքուր պատճենից գործարկել ծրագիրը և ստանալ նույն արդյունքը։

1. **Select the first useful version.** Պահեք այն գործողությունները, որոնցով հնարավոր է ավարտել մեկ ամբողջ հանձնման ընթացք։ Եթե ծրագիրը միայն ստեղծում է առաջադրանքներ, Արամը դեռ չի կարող գրանցել ավարտը։
2. **Name the files.** Գործարկման ֆայլի կողքին նշեք թեստի, հրահանգների և օրինակի տեղերը։ Brief-ը կարդացողը պետք է գտնի ստուգման ապացույցը առանց կոդի ամբողջ ծառը ուսումնասիրելու։
3. **Defer one feature with a trigger.** Հարցրեք՝ ինչ իրական իրավիճակ կփոխի այսօրվա որոշումը։ Այլ համակարգչից պարտադիր հանձնումը պատճառ է հեռավար տարբերակի պահանջները վերանայելու համար։
4. **Evaluate the prompt.** Ստացված փաստաթղթում ընդգծեք մեկ օգտատիրոջ գործողություն և դրա տեսանելի արդյունքը։ Եթե գործառույթը չի օգնում այդ ընթացքին, խնդրեք գործառույթի հիմքը։ Եթե պահանջը հնարավոր չէ ձախողել որևէ կոնկրետ օրինակով, խնդրեք ավելի ճշգրիտ ընդունման պայման։

[Project A file map and walkthrough](../../projects/assignment-tracker/README.md) · [One-page brief](brief.md)

## Practice

1. [03-G · Draft the handoff brief](../../exercises/03-G.md)
2. [03-I · Decide what to defer](../../exercises/03-I.md)
3. [03-Q · Check your understanding](../../exercises/03-Q.md)

[One-page summary](summary.md) · [Roadmap](../../ROADMAP.md)
