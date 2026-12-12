# Module 01 · Choosing how to use AI

**Prerequisites** — Basic Python and Git, a local course copy, Python 3, a browser.  
**Study time** — 60 minutes: lesson and examples 25, guided exercise 12, independent exercise 15, quiz and recap 8.  
**Prompting skill** — Ask for evidence that another person can check.

## Learning objectives

- Choose a mode for learning, research, writing, data analysis and coding.
- Specify which files and actions a task requires.
- Distinguish a prediction from the result of an executed command.
- Check a factual claim against an exact passage in a primary source.

## 1. Start with the evidence you need

Անին ուզում է երկու բան իմանալ․ «Ի՞նչ պետք է անի մեր ծրագիրը» և «Ի՞նչ արեց ծրագիրը վերջին գործարկման ժամանակ»։ Առաջին հարցի համար կարող է բավարար լինել առաջադրանքի նկարագրությունը։ Երկրորդի համար պետք է տեսնել հենց գործարկման արդյունքը։

**AI** նշանակում է արհեստական բանականություն։ **Prompt**-ը հարցը կամ հանձնարարությունն է, որը տալիս եք AI-ին։ **Chat**-ը զրույց է․ այստեղ «chat» ասելով նկատի ունենք աշխատանք միայն հաղորդագրությամբ տրված նյութի հետ։ **Agent**-ը գործիքներ կիրառող օգնական է։ **Workspace**-ն այն աշխատանքային միջավայրն է, որի ֆայլերին կամ հրամաններին agent-ը կարող է հասանելիություն ունենալ։ Նույն զրույցի պատուհանում կարող են հասանելի լինել տարբեր գործիքներ։ Ընտրությունը կախված է տվյալ խնդրի համար հասանելի գործողություններից։

**CSV**-ն աղյուսակային տվյալների տեքստային ձևաչափ է։ Այս դասի ֆայլերում ստորակետն առանձնացնում է դաշտերը։

| Work | Request | Sufficient starting point | Independent check |
|---|---|---|---|
| Learning | Explain why a blank reading differs from zero. | Chat with a tiny example | Predict the outcome on a second example. |
| Research | Check a number attributed to a paper. | Chat for a search plan, browser for the original paper | Find the passage, compared quantities and units. |
| Writing | Shorten a teammate’s handoff note. | Chat with the original note | Compare names, actions, numbers and unresolved items. |
| Data analysis | Count missing readings in the current CSV. | Read the file, or supply its complete contents in chat | Count the blank cells in the original column. |
| Coding | Check what the current tracker does. | Read the relevant test and run it | Inspect its assertion, command, output and exit code. |

1. **Name the decision.** Որոշեք՝ պատասխանն ինչի համար եք օգտագործելու։ Թիմակցին հրահանգ տալու համար անհրաժեշտ է պահպանել գործողության ճշգրիտ անունը։
2. **Identify the input.** Նշեք այն ֆայլը, հատվածը կամ տվյալը, որի հիման վրա կարելի է պատասխանել։ Եթե խնդիրը մեկ նախադասություն խմբագրելն է, տվեք այդ նախադասությունը։
3. **Choose the action.** Ընտրեք այն հասանելիությունը, որը բավարար է ընտրված նյութով աշխատելու համար։
4. **Specify the check.** Նախապես գրեք՝ ինչը կհամարեք ապացույց։ Այդպես կտեսնեք նաև, երբ պատասխանը դեռ լրացուցիչ ստուգման կարիք ունի։

## 2. Match access to the action

**Permission**-ը գործողություն կատարելու թույլտվությունն է։ **Read** թույլտվությամբ agent-ը կարող է մեջբերել հասանելի ֆայլի տողը։ **Edit** թույլտվությամբ կարող է փոփոխություն պահպանել ֆայլում։ **Diff**-ը ցույց է տալիս երկու տարբերակների միջև փոփոխությունները։ **Run** թույլտվությամբ agent-ը կարող է հրաման գործարկել։ Հրամանի ազդեցությունը կախված է հենց հրամանից․ օրինակ՝ թեստը կարող է ժամանակավոր տվյալների ֆայլ ստեղծել։

Codex-ում **sandbox**-ը սահմանափակում է, թե հրամանը որտեղ կարող է գործել։ **Approval policy**-ն որոշում է, թե երբ է պահանջվում հաստատում։ Աշխատանքը սկսելուց առաջ ստուգեք տվյալ միջավայրի կարգավորումները։ Եթե agent-ը տեսնում է թեստի տեքստը, կարող է բացատրել ակնկալվող վարքագիծը։ Գործարկման արդյունքը ստանալու համար դուք կամ agent-ը պետք է կատարեք հրամանը։ [Codex documentation](https://learn.chatgpt.com/docs/agent-approvals-security) · [Source register · AI-02](../../SOURCES.md)

## Worked example 1 · Did the tracker update just one task?

Անին ունի երկու առաջադրանք։ Նա ավարտել է երկրորդը։ Եթե ծրագիրը երկուսն էլ նշի որպես ավարտված, թիմի հաշվետվությունը սխալ կլինի։ **Test**-ը վարքագիծ ստուգող գործարկելի օրինակ է։ **Assertion**-ը թեստի պայմանն է, որը համեմատում է արդյունքը ակնկալվող արժեքի հետ։

**Predict first.** Both tasks start in `todo`. After `status 2 done`, write the expected state of task 1 and task 2. Would checking task 2 alone catch an update to both?

**Expected prediction** — `1 → todo`, `2 → done`։ Միայն երկրորդ տողը ստուգող պայմանը կկատարվի նաև այն դեպքում, երբ երկու տողում էլ գրված է `done`։

**Vague prompt**

```text
Does the tracker work?
```

**Illustrative AI response**

> Yes. The status command marks task 2 as done, so the tracker works.

Պատասխանը լռում է առաջին առաջադրանքի մասին։ Չի երևում նաև՝ օգնականը կարդացե՞լ է կոդը, թե՞ գործարկել է այն։

**Revised prompt**

```text
Work from the Learn2Prompt root. Inspect test_status_changes_only_selected_task
in projects/assignment-tracker/solution/tests/test_tracker.py. Report the two
initial tasks and the two rows expected after updating task 2. Run just that
test and give the command, result and exit code. Do not edit project files.
If execution is unavailable, label the result "not run".
```

**Check the revised result**

1. **Read the assertion.** Բացեք թեստը։ Երկու առաջադրանքն էլ պատկանում են Անիին։ Վերջին ստուգումը կարդում է պահպանված երկու տողերն էլ։ [Tracker test](../../projects/assignment-tracker/solution/tests/test_tracker.py)
2. **Run from the course root.** Այս հրամանն ընտրում է նշված անունով թեստը։

   ```sh
   python3 -m unittest discover -s projects/assignment-tracker/solution/tests -k test_status_changes_only_selected_task -v
   ```

3. **Compare the output.** Դասը պատրաստելիս գործարկվեց մեկ թեստ։ Ելքում երևացին թեստի անունը և `OK` արդյունքը։ **Exit code**-ը ծրագրի ավարտի կոդն է․ այս գործարկման կոդը 0 էր։ Տևողությունը կարող է տարբեր լինել։

**Verified conclusion** — “In the tested two-task case, task 1 stayed in todo and task 2 changed to done.”

**Recovery.** Եթե ստացաք `Ran 0 tests`, ստուգեք ընթացիկ պանակը և `-k`-ից հետո գրված անունը։ Կրկնեք հրամանը և համոզվեք, որ գործարկվել է հենց մեկ թեստ։

## Worked example 2 · What does 198.2 MPa compare?

Պատկերացրեք՝ թիթեղի կենտրոնում և եզրին նույն պահին չափել եք ջերմաստիճանը։ Այդ երկու թվերից կարելի է գտնել դիրքերի տարբերությունը։ Մի դիրքում ջերմաստիճանի փոփոխությունը ժամանակի ընթացքում գտնելու համար պետք է այդ դիրքի ավելի վաղ չափումը։

**Predict first.** After heating, the center is 60 °C and the edge is 70 °C. Which difference can you calculate? What reading would you need to calculate the change at the center?

**Expected prediction** — Եզրը կենտրոնից 10 °C-ով տաք է։ Կենտրոնի ջերմաստիճանի փոփոխությունը հաշվելու համար պետք է նաև կենտրոնի սկզբնական ջերմաստիճանը։

**Vague prompt**

```text
How much stress did heat treatment remove? Cite the titanium paper.
```

**Illustrative AI response**

> Annealing the plate at 600 °C for one hour reduced its residual stress by 198.2 MPa (Figure 2c).

**Revised prompt**

```text
Open https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/ and locate 198.2 MPa.
Use the paragraph discussing Figure 2(c). Quote the shortest passage that
identifies both quantities. Name the material, positions and treatment condition.
Does this passage support a change over time? Give a verdict and one supported
sentence. If you cannot inspect the article, say "unverified".
```

**Check the revised result**

1. **Open the primary source.** **Primary source**-ը սկզբնաղբյուրն է․ այստեղ դա փորձն իրականացրած հեղինակների հոդվածն է։ Բացեք հոդվածը և փնտրեք `198.2 MPa`։ [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/)
2. **Read around the number.** «3. Results and Discussion» բաժնում կարդացեք ամբողջ նախադասությունն ու Figure 2(c)-ի նկարագրությունը։ Անգլերեն բնագրի ստուգված հատվածն է՝ “Residual stress comparison between the center and edge of the plate annealed at 600 °C for 1 h revealed a large difference of 198.2 MPa”։ **Residual stress**-ը նյութում մնացած մեխանիկական լարումն է։ **MPa**-ն մեգապասկալն է՝ լարման միավոր։
3. **Identify the comparison.** Երկու արժեքներն էլ վերաբերում են ջերմամշակումից հետո կատարված չափումներին։ Փոխվում է դիրքը՝ կենտրոն կամ եզր։ Ուստի առաջին պատասխանի՝ ժամանակի ընթացքում նվազման մասին պնդումը չի հիմնավորվում այս հատվածով։ [Source register · SCI-01 and X-01](../../SOURCES.md)
4. **Apply the check to Project B.** Բացեք սինթետիկ՝ ուսուցման համար կազմված տվյալները։ Գտեք երկու տող, որոնց առաջին դաշտում գրված է `2`։ Դրանք նույն դիրքի չափումներն են երկու փուլերում։ Ստուգեք հաշվարկը՝ 102 − 132 = −30 MPa։ Այդ թիվը վերաբերում է ուսումնական օրինակին։ [Raw CSV](../../projects/materials-analysis/data/synthetic_stress.csv) · [Comparison CSV](../../projects/materials-analysis/report/comparison.csv)

**Verified conclusion** — “After annealing at 600 °C for one hour, the authors reported a 198.2 MPa center-to-edge residual stress difference in the titanium plate.”

**Recovery.** Եթե բացվում է միայն հոդվածի վերնագիրը կամ ամփոփագիրը, իսկ պահանջվող հատվածը չեք գտնում, նշեք `unverified`։ Եթե հատվածը հասանելի է, բայց այլ մեծություններ է համեմատում, գրանցեք `unsupported by this passage` և ձևակերպեք ավելի նեղ պնդում։

## Practice and check

1. [01-G · Choose access for five tasks](../../exercises/01-G.md)
2. [01-I · Audit a scientific claim](../../exercises/01-I.md)
3. [01-Q · Check your understanding](../../exercises/01-Q.md)

[One-page summary](summary.md) · [Course roadmap](../../ROADMAP.md)
