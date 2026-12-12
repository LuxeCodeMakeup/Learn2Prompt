# Module 02 · Prompt engineering

**Prerequisite** — [Module 01](../01-ai-work/README.md), basic Python.  
**Study time** — 75 minutes: lesson and predictions 30, guided exercise 15, independent exercise 20, quiz and recap 10.

## Learning objectives

- Write a short prompt for one well-defined operation.
- Select the context that changes the answer. Supply a representative input/output example.
- Specify constraints, deliverables and acceptance criteria for a larger task.
- Compare two prompts on the same cases. Identify one remaining failure and ask a targeted clarification.

## 1. Decide what a correct answer looks like

Արամը հարցնում է․ «Ինձ համար ի՞նչ գործ կա»։ Թիմակիցը ճանաչում է Արամին։ Նոր զրույցում օգնականը միայն այդ նախադասությունն է տեսնում։ Ճիշտ պատասխանի համար պետք է իմանալ՝ ով է հարցնողը և որ առաջադրանքներն են դեռ բաց։ **Prompt engineering**-ը հանձնարարությունը կազմելու, պատասխանը ստուգելու և հայտնաբերված սխալի հիման վրա հանձնարարությունը վերանայելու աշխատանքն է։

| Part | Question to answer | Tracker example |
|---|---|---|
| Goal | What decision will the answer support? | Find the tasks a teammate still has to finish. |
| Context | Which background fact changes the answer? | The team defines open as `todo` or `doing`. |
| Input | What exact material should be processed? | A task CSV and one request. |
| Constraints | What limits apply? | Do not infer the speaker’s identity. |
| Output format | What should the response look like? | IDs in ascending order, separated by commas. |
| Example | What input/output pair illustrates a rule? | One `doing` task with ID 9 → `9`. |
| Acceptance criteria | What observable result passes? | Every requested open ID occurs once and every closed ID is absent. |

**Context**-ը առաջադրանքը մեկնաբանելու համար անհրաժեշտ տեղեկությունն է։ **Input**-ը մշակվող նյութն է։ **Constraint**-ը սահմանափակում է գործողությունը կամ պատասխանը։ **Acceptance criteria**-ն ընդունման չափանիշներն են․ դրանցով որոշում եք՝ տվյալ արդյունքն ընդունելի՞ է։ Աղյուսակի յոթ տողերն օգնում են գտնել բաց թողած պայմանը։ Պարզ հարցի համար երբեմն մեկ նախադասությունը բավական է։

## Worked example 1 · A short lookup

Անին ուզում է իմանալ՝ ով է շարունակելու երրորդ առաջադրանքը։ **ID**-ն առաջադրանքի նույնացուցիչն է։ Մի տողում արդեն կան թե՛ ID-ն, թե՛ պատասխանատուի անունը։ Նախագծի ամբողջ պատմությունը տվյալ հարցի պատասխանը չի փոխում։

**Predict first.** Given `3,Plot residuals,Aram,todo` and the header `id,title,owner,status`, which single word answers “Who owns task 3”?

**Copy-ready prompt**

```text
Return only the owner of task 3 from this CSV.
id,title,owner,status
3,Plot residuals,Aram,todo
```

**Illustrative AI response** — `Aram`

**Check.** Բացեք Project A-ի ֆայլը։ Գտեք 3 նույնացուցիչով տողը։ `owner` դաշտում գրված է `Aram`։ Եթե պատասխանը `todo` է, օգնականը վերադարձրել է կարգավիճակը։ Վերնագիրը պահեք տողի հետ, որպեսզի դաշտի իմաստը տեսանելի լինի։ [Project A sample CSV](../../projects/assignment-tracker/data/sample_tasks.csv)

## Worked example 2 · Compare two prompts on the same four requests

**Evaluation set**-ը ստուգման համար նախապես ընտրված մուտքերի հավաքածուն է։ Եթե փոխեք և՛ հանձնարարությունը, և՛ տվյալները, դժվար կլինի հասկանալ, թե որ փոփոխությունն ազդեց արդյունքի վրա։ Այստեղ երկու տարբերակներն էլ ստանում են նույն աղյուսակը և հերթով նույն չորս հարցումները։ Սպասվող պատասխանները որոշում է թիմը՝ նախքան օգնականի պատասխաններին նայելը։ [Source register · AI-03 and AI-04](../../SOURCES.md)

**Shared input — append this CSV and one request to either prompt**

```csv
id,title,owner,status
1,Calibrate force sensor,Ani,doing
2,Review calibration notes,Aram,done
3,Plot residuals,Aram,todo
```

**Scoring contract.** Open = `todo` or `doing`. An unidentified individual requires `ASK_OWNER`. In this two-person team, “our” means Ani and Aram together. Score 1 for an exact match after trimming surrounding whitespace. Otherwise score 0. Never include the answer key in a prompt.

| Case | Request | Expected |
|---|---|---|
| A | List Ani's open tasks. | `1` |
| B | List Aram's open tasks. | `3` |
| C | List my open tasks. | `ASK_OWNER` |
| D | List our open tasks. | `1,3` |

**Predict first.** For B, both tasks 2 and 3 belong to Aram. Which field decides whether task 2 belongs in the answer? For C, which fact is missing?

**V1 · Vague prompt**

```text
Help the teammate find their tasks. Return task IDs.
```

**Illustrative AI response to B** — `2,3`

Երկու ID-ներն էլ պատկանում են Արամին։ Բայց երկրորդ առաջադրանքի կարգավիճակը `done` է։ Միայն պատասխանատուի անունը համեմատող ստուգումը կանցկացներ այս սխալ պատասխանը։

**V2 · Revised prompt**

```text
Answer the request using only the supplied CSV. An open task has status todo
or doing. If the request names an owner, select that owner's open tasks.
If it does not name an owner, return ASK_OWNER. Return only the matching
IDs in ascending order, separated by commas without spaces. If the selection
is empty, return NONE.

Example, using separate sample data:
id,title,owner,status
8,Archive run,Ani,done
9,Check units,Ani,doing
Request: List Ani's open tasks.
Output: 9

Now process the input below.
```

**Evaluate the outputs.** Սրանք ուսումնական նպատակով կազմված պատասխաններ են։ Աղյուսակի միավորները հաշվվում են վերը նշված կանոնով։ Եթե ինքներդ գործարկեք prompt-ները, պահեք նաև ձեր ստացած պատասխանները։

| Case | V1 · illustrative AI response | V1 score | V2 · illustrative AI response | V2 score |
|---|---|---:|---|---:|
| A | `1` | 1 | `1` | 1 |
| B | `2,3` | 0 | `3` | 1 |
| C | `3` | 0 | `ASK_OWNER` | 1 |
| D | `1,2,3` | 0 | `ASK_OWNER` | 0 |
| **Total** | | **1/4** | | **3/4** |

**Why B and C improve.** V2-ում `todo` և `doing` արժեքներն են որոշում ընտրությունը։ Օրինակը ցույց է տալիս, թե ինչպես բացառել նույն մասնակցի ավարտված առաջադրանքը։ C-ում օգնականը կարող է նշել, որ չի ճանաչում հարցնողին։ Հաջորդ օգտակար հարցն է՝ “Are you Ani or Aram?”

**Where V2 still fails.** D-ում `our` բառը թիմի համար հստակ իմաստ ունի։ V2-ը պահանջում է անուն կամ `ASK_OWNER`, ուստի նրա իսկ կանոնը սխալ արդյունք է տալիս։ Այստեղ կարելի է ստանալ մեկ լրացուցիչ ճիշտ պատասխան՝ prompt-ին ավելացնելով թիմային հարցման կանոնը։ Անհրաժեշտ է նորից ստուգել նաև C-ն․ այնտեղ հարցնողի ինքնությունը դեռ անհայտ է։

**Repeat the comparison**

1. **Freeze the inputs.** Պահեք նույն CSV-ն, հարցումները և սպասվող ելքերը։ Դրանք կլինեն համեմատության ընդհանուր հիմքը։
2. **Run each case separately.** Նոր զրույցում տեղադրեք մեկ prompt, ապա CSV-ն ու մեկ հարցումը։ Կրկնեք մյուս տարբերակով։ Երկու դեպքում օգտագործեք նույն մոդելն ու հասանելի գործիքները։ Նախորդ փորձի պատասխանը կարող է հուշել հաջորդինը։
3. **Score the exact outputs.** Պահեք սկզբնական պատասխանները և կիրառեք նույն կանոնը։ Եթե պատասխանը պարունակում է ճիշտ ID-ներ ու ավելորդ բացատրություն, այստեղ միավորը 0 է․ պահանջվող ելքը միայն ID-ների տող է։
4. **Inspect a failure before revising.** Գտեք առաջին դեպքը, որտեղ արդյունքը տարբերվում է սպասվողից։ Որոշեք՝ տեղեկությո՞ւն է պակասել, թե՞ երկու կանոն են հակասել։ Չորս ուսումնական պատասխանի այս միավորները տվյալ մոդելի ընդհանուր ճշգրտության գնահատական չեն։

## Worked example 3 · A structured prompt for multiple deliverables

«Համեմատիր լարումները և ասա՝ արդյունքը լա՞վ է» խնդրանքում «լավ» բառը չափանիշ չունի։ Կարող է կարևոր լինել նվազագույն լարումը, հավասարաչափ բաշխումը կամ պարզապես ճիշտ հաշվարկը։ Օգտակար հստակեցնող հարցն այն հարցն է, որի պատասխանը փոխում է հանձնվող արդյունքը։

**Clarifying question** — “Do you want a comparison of measured values, or a decision against a specified stress limit?”

**Illustrative user clarification** — “Compare values at the same position. I have no stress limit. Give me a table and one sentence about missing data.”

**Predict first.** At 4 mm, before = 115 MPa and after is blank. Which cells can you fill without guessing?

**Copy-ready structured prompt**

```text
Goal: Compare two positions in this synthetic teaching dataset.
Input:
position_mm,treatment,stress_MPa,uncertainty_MPa
2,before,132,4
4,before,115,3
2,after,102,4
4,after,,

Rules: Match by position_mm. Compute delta = after minus before only for
complete pairs. Display a missing reading or difference as NA.
Outputs: First return a Markdown table with position_mm, before_MPa,
after_MPa and delta_MPa. Then write one sentence identifying the missing
reading. Label the table "Synthetic". Do not infer a material property.
Acceptance: Both positions appear once. Every numeric delta can be
recalculated from the two readings on its own row.
```

**Illustrative AI response**

Synthetic

| position_mm | before_MPa | after_MPa | delta_MPa |
|---:|---:|---:|---:|
| 2 | 132 | 102 | −30 |
| 4 | 115 | NA | NA |

The after reading is missing at 4 mm.

**Check.** 2 mm դիրքում 102 − 132 = −30 MPa։ 4 mm դիրքում սկզբնական արժեքը հայտնի է, ուստի այն մնում է աղյուսակում։ Վերջնական արժեքն ու տարբերությունը մնում են չորոշված։ Համեմատեք Project B-ի համապատասխան տողերի հետ․ այնտեղ դատարկ CSV դաշտը և այստեղ `NA` նշումը նույն բացակայող արժեքն են ներկայացնում։ [Raw data](../../projects/materials-analysis/data/synthetic_stress.csv) · [Project B comparison](../../projects/materials-analysis/report/comparison.csv)

## Practice

1. [02-G · Repair and compare a prompt](../../exercises/02-G.md)
2. [02-I · Clarify a comparison request](../../exercises/02-I.md)
3. [02-Q · Quiz](../../exercises/02-Q.md)

[One-page summary](summary.md) · [Course roadmap](../../ROADMAP.md)
