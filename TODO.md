# TODO · Learn2Prompt study guide

**[Start here](README.md) → [Module 01](modules/01-ai-work/README.md) → [01-G](exercises/01-G.md) → [01-I](exercises/01-I.md) → [01-Q](exercises/01-Q.md)**

Առաջին անգամ բացելիս հետևիր վերևի հղումներին։ Եթե նախընտրում ես PDF-ը, բացիր [ամբողջ գիրքը](handbooks/Learn2Prompt.pdf) և սկսիր 2-րդ էջից։ Դասի երկու տարբերակներում նյութը նույնն է։ Փորձերի համար պետք են նաև նախագծերի ֆայլերը։

[Study order](#study-order) · [File map](#file-map) · [Project A](#project-a) · [Project B](#project-b) · [Capstone](#capstone) · [Prompt library](#prompt-library) · [Illustrated notes](#illustrated-notes) · [Answers](#answers) · [Maintenance](#maintenance)

## First session

- [ ] **Open the course folder.** Դասընթացի հիմնական պանակում կողք կողքի կտեսնես `README.md`, `TODO.md`, `modules/` և `projects/`։ Եթե ներբեռնել ես ZIP-ը, նախ բացիր այն առանձին պանակում։
- [ ] **Check the files.** Հիմնական պանակում գործարկիր ստորև տրված հրամանները։ Առաջինը ստուգում է ֆայլերն ու հղումները։ Հաջորդ երկուսը ստեղծում են ուղեցույցի ու առաջընթացի ցուցակի անձնական պատճենները։ Եթե ֆայլերն արդեն կան, քո նշումները պահպանվում են։

```sh
python3 tools/check_structure.py
if [ ! -e TODO.local.md ]; then cp TODO.md TODO.local.md; fi
if [ ! -e PROGRESS.local.md ]; then cp PROGRESS.md PROGRESS.local.md; fi
```

- [ ] **Read the three PASS lines.** Եթե ստուգումը նշում է բացակայող ֆայլ, ստուգիր՝ ամբողջ պանակը ներբեռնե՞լ ես։ Եթե Python-ը չի գործարկվում, բացիր [Setup and study routine](README.md#setup-and-study-routine) բաժինը։
- [ ] **Complete Module 01.** Առաջին դասին հատկացրու մոտ 60 րոպե։ [01-G](exercises/01-G.md)-ի համար կազմիր հինգ տողանոց աղյուսակ։ [01-I](exercises/01-I.md)-ի համար գտիր հոդվածի այն նախադասությունը, որով կարելի է ստուգել պնդումը։ Պահիր քո պատասխանը մինչև լուծումը բացելը։

## Study order

**14 hours · 5 weeks.** Էջերը վերաբերում են [172 էջանոց գրքին](handbooks/Learn2Prompt.pdf)։ `PDF` հղումը բացում է առանձին ձեռնարկը։ Դրա էջերը սկսվում են 1-ից։

1. **Lesson → Notes.** Կարդա դասը։ Մինչև օրինակի պատասխանը բացելը գրիր քո կանխատեսումը։ Պատկերներն ու դրանց բացատրությունները կգտնես ձեռնարկի `Illustrated notes` բաժնում։
2. **G → I → Q.** `G`-ն քայլերով ուղղորդվող վարժությունն է։ `I`-ն ինքնուրույն աշխատանքն է։ `Q`-ն հինգ հարցից կազմված գիտելիքների ստուգումն է։
3. **Check → Summary.** Քո արդյունքը համեմատիր առաջադրանքի `Pass criteria` բաժնի հետ։ Հետո բացիր [նույն համարով լուծումը](#answers)։ Եթե արդյունքները տարբերվում են, գտիր առաջին տարբերությունը և կրկնիր այդ քայլը։ Վերջում կարդա մեկ էջանոց ամփոփումը։
4. **Record → Continue.** `PROGRESS.local.md`-ում նշիր ավարտած քայլերը։ Հաջորդ անգամ շարունակիր առաջին չնշված քայլից։ Եթե ընդհատել ես փորձը, պահիր նաև աշխատանքային պանակի ուղին, վերջին հրամանն ու ստացած արդյունքը։

| Week | Lesson | Book pages | Practice in order | Finish |
|---|---|---:|---|---|
| 1 | [01 · Choosing how to use AI](modules/01-ai-work/README.md) · [PDF](handbooks/Learn2Prompt-01-ai-work.pdf) | 2–16 | [01-G](exercises/01-G.md) → [01-I](exercises/01-I.md) → [01-Q](exercises/01-Q.md) | [Summary](modules/01-ai-work/summary.md) |
| 1 | [02 · Prompt engineering](modules/02-prompt-engineering/README.md) · [PDF](handbooks/Learn2Prompt-02-prompt-engineering.pdf) | 17–31 | [02-G](exercises/02-G.md) → [02-I](exercises/02-I.md) → [02-Q](exercises/02-Q.md) | [Summary](modules/02-prompt-engineering/summary.md) |
| 2 | [03 · From idea to project brief](modules/03-project-brief/README.md) · [PDF](handbooks/Learn2Prompt-03-project-brief.pdf) | 32–46 | [03-G](exercises/03-G.md) → [03-I](exercises/03-I.md) → [03-Q](exercises/03-Q.md) | [Summary](modules/03-project-brief/summary.md) |
| 2 | [04 · Working with a coding agent](modules/04-coding-agent/README.md) · [PDF](handbooks/Learn2Prompt-04-coding-agent.pdf) | 47–63 | [04-G](exercises/04-G.md) → [04-I](exercises/04-I.md) → [04-Q](exercises/04-Q.md) | [Summary](modules/04-coding-agent/summary.md) |
| 3 | [05 · Git and GitHub collaboration](modules/05-git-collaboration/README.md) · [PDF](handbooks/Learn2Prompt-05-git-collaboration.pdf) | 64–82 | [05-G](exercises/05-G.md) → [05-I](exercises/05-I.md) → [05-Q](exercises/05-Q.md) | [Summary](modules/05-git-collaboration/summary.md) |
| 3 | [06 · Debugging and testing with AI](modules/06-debugging/README.md) · [PDF](handbooks/Learn2Prompt-06-debugging.pdf) | 83–99 | [06-G](exercises/06-G.md) → [06-I](exercises/06-I.md) → [06-Q](exercises/06-Q.md) | [Summary](modules/06-debugging/summary.md) |
| 4 | [07 · Data and research workflows](modules/07-data-workflows/README.md) · [PDF](handbooks/Learn2Prompt-07-data-workflows.pdf) | 100–118 | [07-G](exercises/07-G.md) → [07-I](exercises/07-I.md) → [07-Q](exercises/07-Q.md) | [Summary](modules/07-data-workflows/summary.md) |
| 4 | [08 · Finishing and shipping a project](modules/08-shipping/README.md) · [PDF](handbooks/Learn2Prompt-08-shipping.pdf) | 119–136 | [08-G](exercises/08-G.md) → [08-I](exercises/08-I.md) → [08-Q](exercises/08-Q.md) | [Summary](modules/08-shipping/summary.md) |
| 5 | [09 · Capstone](modules/09-capstone/README.md) · [PDF](handbooks/Learn2Prompt-09-capstone.pdf) | 137–164 | [09-G](exercises/09-G.md) → [09-I](exercises/09-I.md) → [09-Q](exercises/09-Q.md) | [Summary](modules/09-capstone/summary.md) |

## Ready to move on

Յուրաքանչյուր մոդուլից հետո ստուգիր՝ կարո՞ղ ես ցույց տալ հետևյալ արդյունքը։ Ամբողջ մոդուլն ավարտելիս նշիր համապատասխան վանդակը `TODO.local.md`-ում։ Առանձին վարժությունների համար օգտագործիր `PROGRESS.local.md`-ը։

- [ ] **01 · Verify a source.** Կարող ես աղբյուրի ճշգրիտ հատվածով հիմնավորել կամ մերժել պնդումը։
- [ ] **02 · Compare prompts.** Նույն մուտքերով գնահատել ես երկու prompt և գտել դեպք, երբ նոր տարբերակն էլ սխալվում է։
- [ ] **03 · Write the brief.** Մեկ էջում նկարագրել ես Անիի ու Արամի աշխատանքը և նշել՝ ինչ փորձով կստուգես յուրաքանչյուր պահանջը։
- [ ] **04 · Review a change.** Կարող ես ցույց տալ, թե որ տողերը փոխվեցին և որ թեստն է բացահայտում հին սխալը։
- [ ] **05 · Collaborate.** Երկրորդ պատճենից ստուգել ես, որ բախումը լուծելուց ու սխալ փոփոխությունը հետ շրջելուց հետո պահպանվել են պայմանավորված տվյալները։
- [ ] **06 · Prove the fix.** Նույն թեստը սխալ տարբերակում ձախողվել է, իսկ ուղղումից հետո՝ անցել։
- [ ] **07 · Verify a chart.** Սինթետիկ տվյալներից ստացել ես գծապատկեր։ Ձեռքով ստուգել ես մեկ դիրքի փոփոխությունը և բացատրել բացակայող չափման ազդեցությունը։
- [ ] **08 · Rehearse a handoff.** Նոր պանակում միայն նախագծի `README.md`-ով կրկնել ես գործարկումը։ Գիտես՝ առցանց տարբերակում ով ինչ իրավունք է ստանալու։
- [ ] **09 · Submit.** Կրկնել ես Project A-ի օրինակը։ Project B-ի համար պատրաստել ես 14 ֆայլը, հավաքել առնվազն 80 միավոր 100-ից և կատարել [երեք պարտադիր պայմանները](capstone/rubric.md)։

## File map

Նույն անունով ֆայլեր կան տարբեր պանակներում։ Օրինակ՝ հիմնական `README.md`-ում կգտնես ամբողջ դասընթացի տեղադրման քայլերը։ `modules/`-ի ներսում նույն անունով ֆայլը դաս է։ `projects/`-ի ներսում այն բացատրում է կոնկրետ ծրագրի գործարկումը։

| File or folder | What it contains and when to use it |
|---|---|
| [README.md](README.md) | Նախապայմանները, տեղադրումը, ամբողջ դասընթացի հղումներն ու օգտագործման պայմանները։ |
| `TODO.md` | Այս ուղեցույցը։ Օգտագործիր հաջորդ ֆայլն ընտրելու համար։ |
| [ROADMAP.md](ROADMAP.md) | Մոդուլների նախապայմանները, տևողությունն ու ակնկալվող հմտությունները։ Այստեղից պլանավորիր շաբաթդ։ |
| [PROGRESS.md](PROGRESS.md) | Յուրաքանչյուր դասի, վարժության, հարցաշարի և նախագծի փուլի նշման վանդակները։ Պահիր քո նշումները `PROGRESS.local.md`-ում։ |
| [SOURCES.md](SOURCES.md) | Հոդվածներ, պաշտոնական փաստաթղթեր, ստուգված հատվածներ և մեկ սխալ վերագրում։ Դասում նշված կոդը, օրինակ՝ `SCI-01`, որոնիր այստեղ։ |
| `modules/NN-…/` | `NN`-ը մոդուլի երկնիշ համարն է։ [README.md](modules/01-ai-work/README.md)-ում դասն ու օրինակներն են։ [summary.md](modules/01-ai-work/summary.md)-ում արագ հիշելու քայլերն են։ |
| `exercises/` | Առաջադրանքների մուտքերը, հանձնելիք արդյունքներն ու ստուգման պայմանները։ Օրինակ՝ [05-I.md](exercises/05-I.md)։ |
| `solutions/` | Նույն անունով ֆայլում կգտնես օրինակելի պատասխանը, ստուգման հրամանները կամ հիմնավորումը։ Օրինակ՝ [05-I.md](solutions/05-I.md)։ |
| `handbooks/` | [Ցանկը](handbooks/README.md) կապում է ինը պատկերազարդ ձեռնարկները դասերի հետ։ Այստեղ են նաև ամբողջ գիրքն ու [մեկ էջանոց brief-ը](handbooks/03-project-brief-one-page.pdf)։ |
| `handbooks/assets/` | Պատկերները, դրանց բացատրություններն ու PDF-ի ձևավորումը։ [Illustrated notes](#illustrated-notes) աղյուսակում նյութերը խմբավորված են ըստ դասի։ |
| `projects/` | [Project A](#project-a)-ի և [Project B](#project-b)-ի գործարկվող ծրագրերը, տվյալներն ու թեստերը։ Բացիր այն ժամանակ, երբ դասը հղում է տալիս նախագծին։ |
| `prompts/` | [Յոթ ձևանմուշ](prompts/README.md)՝ լրացված օրինակներով ու ստուգման եղանակներով։ Ընտրիր ըստ աշխատանքի տեսակի։ |
| `capstone/` | [Ավարտական աշխատանքի երկու մասերը](capstone/README.md), քայլերը, պահանջվող ֆայլերը և գնահատման կանոնները։ |
| `tools/` | Դասընթացի ֆայլերը ստուգող, PDF-ները և ZIP-ը պատրաստող գործիքները։ [Maintenance](#maintenance) բաժնում նշված է յուրաքանչյուրի դերը։ |

## Project A

**Two-person assignment tracker · Modules 01–06, 08–09.** [Project README](projects/assignment-tracker/README.md)։ Անին ու Արամը հերթով աշխատում են նույն համակարգչում։ Նրանց առաջադրանքները պահվում են նույն SQLite ֆայլում։

| Path inside `projects/assignment-tracker/` | Purpose |
|---|---|
| [data/README.md](projects/assignment-tracker/data/README.md) · [sample_tasks.csv](projects/assignment-tracker/data/sample_tasks.csv) | Սյունակների բացատրությունն ու փորձի ավարտին սպասվող երեք տողերը։ CSV-ն համեմատության օրինակ է։ Ծրագիրն աշխատում է SQLite ֆայլով։ |
| [starter/README.md](projects/assignment-tracker/starter/README.md) · [tracker.py](projects/assignment-tracker/starter/tracker.py) · [tests/test_tracker.py](projects/assignment-tracker/starter/tests/test_tracker.py) | Սկզբնական ծրագիրը ստեղծում և ցուցադրում է առաջադրանքներ։ Չորս թեստեր ստուգում են այդ տարբերակը։ |
| [solution/README.md](projects/assignment-tracker/solution/README.md) · [tracker.py](projects/assignment-tracker/solution/tracker.py) · [tests/test_tracker.py](projects/assignment-tracker/solution/tests/test_tracker.py) | Ամբողջական տարբերակը նաև փոխում է պատասխանատուին ու կարգավիճակը և ամփոփում առաջընթացը։ Այստեղ ութ թեստ կա։ |
| [prompt-trace.md](projects/assignment-tracker/prompt-trace.md) · [evidence/owner-wide-update.patch](projects/assignment-tracker/evidence/owner-wide-update.patch) · [verification.md](projects/assignment-tracker/evidence/verification.md) | Ուսումնական prompt-ները, մեկ առաջադրանքի փոխարեն մի քանիսը փոխող սխալը և այն բացահայտած փորձի արդյունքը։ |

## Project B

**Materials-science analysis · Modules 01–02, 06–09.** [Project README](projects/materials-analysis/README.md)։ Հրամանները գործարկիր `projects/materials-analysis/` պանակից։ Այստեղ սինթետիկ տվյալներով համեմատում ես ջերմամշակումից առաջ և հետո նույն դիրքերում չափված լարումները։

| Path inside `projects/materials-analysis/` | Purpose |
|---|---|
| [data/README.md](projects/materials-analysis/data/README.md) · [synthetic_stress.csv](projects/materials-analysis/data/synthetic_stress.csv) | Տվյալների ծագումը, չափման միավորները, դատարկ դաշտերի իմաստը և սկզբնական տողերը։ |
| [measurements.py](projects/materials-analysis/measurements.py) · [requirements.txt](projects/materials-analysis/requirements.txt) | Առաջին ֆայլը կարդում և ստուգում է տվյալները։ Երկրորդում նշված են ամբողջական վերլուծության համար անհրաժեշտ փաթեթների տարբերակները։ |
| [starter/README.md](projects/materials-analysis/starter/README.md) · [analysis.py](projects/materials-analysis/starter/analysis.py) · [tests/test_analysis.py](projects/materials-analysis/starter/tests/test_analysis.py) | Սկզբնական ծրագիրը հաշվում է տողերը, առկա և բացակայող չափումները։ Այստեղ չորս թեստ կա։ |
| [solution/README.md](projects/materials-analysis/solution/README.md) · [analysis.py](projects/materials-analysis/solution/analysis.py) · [tests/test_analysis.py](projects/materials-analysis/solution/tests/test_analysis.py) | Ծրագիրը համադրում է դիրքերը և ստեղծում հաշվետվություն։ Յոթ թեստեր ստուգում են նաև մուտքի սխալները։ |
| [report/comparison.csv](projects/materials-analysis/report/comparison.csv) · [stress.png](projects/materials-analysis/report/stress.png) · [interpretation.md](projects/materials-analysis/report/interpretation.md) | Ստուգման համար պահված աղյուսակը, գծապատկերն ու մեկնաբանությունը։ Քո հաշվետվությունը ստեղծիր նոր պանակում և համեմատիր այս երեք ֆայլերի հետ։ |
| [prompt-trace.md](projects/materials-analysis/prompt-trace.md) · [evidence/row-order.patch](projects/materials-analysis/evidence/row-order.patch) · [verification.md](projects/materials-analysis/evidence/verification.md) | Օրինակը ցույց է տալիս, թե ինչ սխալ է առաջանում, երբ չափումները համադրում ես ըստ տողերի հերթականության։ |

**File names.** `.py`-ն Python-ի ծրագիր է։ `tests/` պանակում վարքը ստուգող ծրագրերն են։ `.patch` ֆայլն արձանագրում է կոդի փոփոխությունը։ Սխալը վերարտադրելու համար այդ փոփոխությունը կիրառիր դասում նշված ժամանակավոր պատճենի վրա։

## Lab files

- **03 · Project brief.** [brief.md](modules/03-project-brief/brief.md)-ում օգտատերերը, աշխատանքի հերթականությունն ու ընդունման պայմաններն են։ Վարժությունից հետո համեմատիր դրանք քո մեկ էջի հետ։
- **04 · Scaffold.** `scaffold/`-ը ծրագրի առաջին գործարկվող կառուցվածքն է։ [README.md](modules/04-coding-agent/scaffold/README.md)-ում գործարկման քայլերն են։ [AGENTS.md](modules/04-coding-agent/scaffold/AGENTS.md)-ում այս օրինակի խմբագրման կանոններն են։ [tracker.py](modules/04-coding-agent/scaffold/tracker.py)-ն ծրագիրն է, իսկ [test_tracker.py](modules/04-coding-agent/scaffold/tests/test_tracker.py)-ն ստուգում է դրա վարքը։
- **04 · Two separate changes.** [scaffold-review.patch](modules/04-coding-agent/scaffold-review.patch)-ը վերաբերում է սկզբնական ծրագրում տվյալների պահպանմանը։ Մյուս փորձի համար վերցրու Project A-ի ամբողջական տարբերակի առանձին պատճեն։ Նախ կիրառիր [status-test.patch](modules/04-coding-agent/status-test.patch)-ը և ստուգիր ձախողումը։ Հետո կիրառիր [status-fix.patch](modules/04-coding-agent/status-fix.patch)-ը։
- **05 · Git lab.** [setup.sh](modules/05-git-collaboration/setup.sh)-ը ստեղծում է երկու աշխատանքային պատճեն ու ընդհանուր տեղային Git պահոց։ Սկսիր դասի առաջին հրամանից, որպեսզի պահպանես պանակի ուղին։
- **07 · Independent check.** [audit.py](modules/07-data-workflows/audit.py)-ը սկզբնական տողերով ստուգում է հաշվետվության աղյուսակը։ [test_audit.py](modules/07-data-workflows/test_audit.py)-ը ստուգում է հենց այդ գործիքը։ [synthetic-check.csv](modules/07-data-workflows/synthetic-check.csv)-ն երկրորդ սինթետիկ օրինակն է։ [plot_notes.py](modules/07-data-workflows/plot_notes.py)-ը ստեղծում է դասի երկու լրացուցիչ գծապատկերները։

## Capstone

**Module 09 · Book pages 137–164.** Այստեղ առաջին նախագիծը կրկնում ես պատրաստի օրինակով։ Երկրորդում ինքնուրույն ավելացնում ես նոր հաշվարկ։

1. **Read [worked.md](capstone/worked.md).** Հետևիր Project A-ի ընթացքին՝ սկզբնական գաղափարից մինչև փոխանցման որոշումը։
2. **Complete [09-G](exercises/09-G.md).** [check_handoff.py](capstone/check_handoff.py)-ը ստուգում է, թե որ առաջադրանքն է փոխվել։ [duplicate-title.patch](capstone/duplicate-title.patch)-ը ժամանակավոր պատճենում ստեղծում է նույն վերնագրով առաջադրանքները շփոթելու սխալը։
3. **Plan [09-I](exercises/09-I.md).** [independent.md](capstone/independent.md)-ում հետազոտական հարցն ու 14 պահանջվող ֆայլերն են։ Նախ կարդա [rubric.md](capstone/rubric.md)-ի գնահատման պայմանները։ Հետո աշխատիր [milestones.md](capstone/milestones.md)-ի չորս փուլերով։
4. **Verify your work.** Նոր պանակում կրկնիր հաշվարկը և համեմատիր երկու CSV ֆայլերը նախորդ արդյունքների հետ։ Հետո պատասխանիր [09-Q](exercises/09-Q.md)-ի հարցերին։
5. **Compare after submission.** [09-I լուծումը](solutions/09-I.md) բացատրում է, թե ինչպես հավաքել ստուգման պատճենը։ `capstone/reference-b/` պանակում Project B-ի լրացումներն են՝ [գործարկման քայլերը](capstone/reference-b/README.md), [հաշվարկը](capstone/reference-b/sensitivity.py), [վեց թեստը](capstone/reference-b/test_sensitivity.py), [սպասվող աղյուսակը](capstone/reference-b/sensitivity.csv) և [ստուգման արձանագրությունը](capstone/reference-b/evidence.md)։

## Prompt library

[prompts/README.md](prompts/README.md) · **Book pages 165–172.** Յուրաքանչյուր ֆայլում կան օգտագործման պայմանը, ձևանմուշը, լրացված օրինակը և արդյունքի ստուգումը։

| File | Use it to |
|---|---|
| [learning.md](prompts/learning.md) | Կանխատեսել հրամանի արդյունքը և ստուգել այն։ |
| [research.md](prompts/research.md) | Համեմատել պնդումը սկզբնաղբյուրի հատվածի հետ։ |
| [planning.md](prompts/planning.md) | Անորոշ ցանկությունը դարձնել ստուգելի պահանջ։ |
| [implementation.md](prompts/implementation.md) | Սահմանել, թե ծրագրի որ վարքը փոխել և ինչը պահպանել։ |
| [debugging.md](prompts/debugging.md) | Նախ վերարտադրել սխալը և գտնել դրա պատճառը։ |
| [review.md](prompts/review.md) | Ստուգել առաջարկված փոփոխությունը հակաօրինակով։ |
| [release.md](prompts/release.md) | Կրկնել գործարկումը թիմակցի պայմաններում և արձանագրել արդյունքը։ |

## Illustrated notes

`handbooks/assets/` պանակում `NN-reading.md`-ն բացատրում է առաջին պատկերը։ `NN-transfer.md`-ում նույն գաղափարը կիրառում ես այլ իրավիճակում։ `NN-evidence.md`-ն տալիս է լրացուցիչ ստուգում։ `.svg`, `.png` և `.jpg` ֆայլերը պատկերներ են։ PDF-ով սովորելիս դրանք արդեն տեսնում ես դասում։

| Module | Notes in order | Figures |
|---|---|---|
| 01 | [reading](handbooks/assets/01-reading.md) → [transfer](handbooks/assets/01-transfer.md) → [evidence](handbooks/assets/01-evidence.md) | [kang-fig2.jpg](handbooks/assets/kang-fig2.jpg) |
| 02 | [reading](handbooks/assets/02-reading.md) → [transfer](handbooks/assets/02-transfer.md) → [evidence](handbooks/assets/02-evidence.md) | [scores.svg](handbooks/assets/scores.svg) · [rank.svg](handbooks/assets/rank.svg) |
| 03 | [reading](handbooks/assets/03-reading.md) → [transfer](handbooks/assets/03-transfer.md) → [evidence](handbooks/assets/03-evidence.md) | [task-handoff.svg](handbooks/assets/task-handoff.svg) · [store-paths.svg](handbooks/assets/store-paths.svg) |
| 04 | [reading](handbooks/assets/04-reading.md) → [transfer](handbooks/assets/04-transfer.md) → [evidence](handbooks/assets/04-evidence.md) | [04-loop.svg](handbooks/assets/04-loop.svg) · [04-lanes.svg](handbooks/assets/04-lanes.svg) |
| 05 | [reading](handbooks/assets/05-reading.md) → [transfer](handbooks/assets/05-transfer.md) → [evidence](handbooks/assets/05-evidence.md) | [05-states.svg](handbooks/assets/05-states.svg) · [05-history.svg](handbooks/assets/05-history.svg) |
| 06 | [reading](handbooks/assets/06-reading.md) → [transfer](handbooks/assets/06-transfer.md) → [evidence](handbooks/assets/06-evidence.md) | [06-tracker.svg](handbooks/assets/06-tracker.svg) · [06-pairs.svg](handbooks/assets/06-pairs.svg) |
| 07 | [reading](handbooks/assets/07-reading.md) → [transfer](handbooks/assets/07-transfer.md) → [evidence](handbooks/assets/07-evidence.md) | [07-pairs.png](handbooks/assets/07-pairs.png) · [07-correlation.png](handbooks/assets/07-correlation.png) · [stress.png](projects/materials-analysis/report/stress.png) |
| 08 | [reading](handbooks/assets/08-reading.md) → [transfer](handbooks/assets/08-transfer.md) → [evidence](handbooks/assets/08-evidence.md) | [08-rebuild.svg](handbooks/assets/08-rebuild.svg) · [08-storage.svg](handbooks/assets/08-storage.svg) |
| 09 | [reading](handbooks/assets/09-reading.md) → [transfer](handbooks/assets/09-transfer.md) → [evidence](handbooks/assets/09-evidence.md) | [09-ids.svg](handbooks/assets/09-ids.svg) · [09-omission.svg](handbooks/assets/09-omission.svg) |

## Answers

Նույն համարն ու տառը ցույց են տալիս համապատասխան առաջադրանքն ու պատասխանը։ Օրինակ՝ `exercises/06-I.md`-ը ինքնուրույն աշխատանքի պայմանն է, իսկ `solutions/06-I.md`-ը դրա լուծումն է։ `Q` սյունակում հարցերի ճիշտ պատասխաններն ու հիմնավորումներն են։

| Module | G · Guided solution | I · Independent solution | Q · Answer key |
|---|---|---|---|
| 01 | [01-G.md](solutions/01-G.md) | [01-I.md](solutions/01-I.md) | [01-Q.md](solutions/01-Q.md) |
| 02 | [02-G.md](solutions/02-G.md) | [02-I.md](solutions/02-I.md) | [02-Q.md](solutions/02-Q.md) |
| 03 | [03-G.md](solutions/03-G.md) | [03-I.md](solutions/03-I.md) | [03-Q.md](solutions/03-Q.md) |
| 04 | [04-G.md](solutions/04-G.md) | [04-I.md](solutions/04-I.md) | [04-Q.md](solutions/04-Q.md) |
| 05 | [05-G.md](solutions/05-G.md) | [05-I.md](solutions/05-I.md) | [05-Q.md](solutions/05-Q.md) |
| 06 | [06-G.md](solutions/06-G.md) | [06-I.md](solutions/06-I.md) | [06-Q.md](solutions/06-Q.md) |
| 07 | [07-G.md](solutions/07-G.md) | [07-I.md](solutions/07-I.md) | [07-Q.md](solutions/07-Q.md) |
| 08 | [08-G.md](solutions/08-G.md) | [08-I.md](solutions/08-I.md) | [08-Q.md](solutions/08-Q.md) |
| 09 | [09-G.md](solutions/09-G.md) | [09-I.md](solutions/09-I.md) | [09-Q.md](solutions/09-Q.md) |

## Maintenance

Սկսելու համար այս ֆայլերը խմբագրելու կարիք չկա։ Դրանք օգտակար են, երբ ուզում ես ստուգել կամ փոփոխել հենց դասընթացը։

| File | Purpose |
|---|---|
| [VERIFICATION.md](VERIFICATION.md) | Կատարված փորձերի հրամանները, արդյունքներն ու չստուգված դեպքերը։ |
| [BUILD_STATUS.md](BUILD_STATUS.md) | Դասընթացի պատրաստման և հրապարակման վիճակը։ Ուսանողի առաջընթացը նշվում է առանձին։ |
| [AGENTS.md](AGENTS.md) | Հեղինակների ու AI գործակալների աշխատանքի բաշխման կանոնները։ |
| [LICENSE](LICENSE) · [Figure credits](handbooks/README.md) | Դասընթացի բնօրինակ նյութերի MIT-0 պայմանները և ուրիշ հեղինակների պատկերների առանձին պահանջները։ |
| [.gitignore](.gitignore) · [A](projects/assignment-tracker/.gitignore) · [B](projects/materials-analysis/.gitignore) · [Scaffold](modules/04-coding-agent/scaffold/.gitignore) | Git-ի համար նշում են, թե որ տեղային ֆայլերը բաց թողնել։ Օրինակ՝ անձնական նշումները, տվյալների բազաներն ու ժամանակավոր միջավայրերը։ |
| [tools/check_structure.py](tools/check_structure.py) | Ստուգում է պահանջվող ֆայլերը, առաջադրանքների համարներն ու տեղային հղումները։ |
| [tools/build_handbooks.py](tools/build_handbooks.py) · [print.css](handbooks/assets/print.css) | Ծրագիրը հավաքում է ձեռնարկները դասերի ֆայլերից։ Ոճերի ֆայլը սահմանում է էջերի տեսքը։ |
| [tools/prepare_review.py](tools/prepare_review.py) · [review-files.txt](tools/review-files.txt) | Ծրագիրը ստուգում է ձեռնարկները։ ZIP-ի համար վերցնում է ցուցակում նշված ֆայլերը։ |

**Downloads.** `Learn2Prompt-Complete.zip`-ում կան սովորելու համար անհրաժեշտ բոլոր ֆայլերը։ `Learn2Prompt-Complete.bundle`-ը պարունակում է նաև Git-ի պատմությունը։ Կարող ես նաև դասընթացը կլոնավորել GitHub-ից։ [README.md](README.md)-ում նշված է յուրաքանչյուր տարբերակով սկսելու կարգը։

[Open Module 01](modules/01-ai-work/README.md) · [Study order](#study-order) · [Progress checklist](PROGRESS.md)
