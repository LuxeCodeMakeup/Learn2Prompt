# Module 07 · Data and research workflows

**Prerequisite** — [Module 06](../06-debugging/README.md), Python 3.12 with `venv`, a POSIX shell, `mktemp` and access to the packages in [requirements.txt](../../projects/materials-analysis/requirements.txt).\
**Study time** — 110 minutes. Lesson and illustrated notes 55, guided exercise 20, independent exercise 25, quiz 5, summary 5.\
**Prompting skill** — Ask for an explicit comparison, matching by position, an independent calculation and a claim limited to the available evidence.

## Overview

Անին թիթեղի վեց դիրքում ուզում է համեմատել լարումը ջերմամշակումից առաջ և հետո։ Արամի աղյուսակում երկու փուլերն էլ ունեն վեց տող։ Արդյո՞ք հնարավոր է հաշվել վեց տարբերություն։ Պատասխանը ստանալու համար պետք է իմանալ՝ որ դիրքին է վերաբերում յուրաքանչյուր տողը և որ տողերում կա չափման արժեք։

[Project B](../../projects/materials-analysis/README.md)-ի տվյալները **synthetic data** են։ Թվերը ձեռքով են կազմվել ուսուցման համար։ Դրանցով կարելի է ստուգել հաշվարկի եղանակը։ Իրական թիթեղի հատկությունները գնահատելու համար անհրաժեշտ են փորձի տվյալներ։

## Learning objectives

- Check a scientific claim against the actual comparison in a paper.
- Validate units, keys and missing readings before creating a report.
- Recalculate signed changes by position and explain the denominator.
- Distinguish measurement uncertainty, spatial spread and missingness.
- Compare a prompt response with the raw rows, exported table and chart.

## 1. Choose the comparison before the calculation

**Residual stress**-ը մեխանիկական լարումն է, որը պահպանվում է նյութում արտաքին բեռի բացակայության դեպքում։ **Provenance**-ը տեղեկություն է տվյալների ծագման և մշակման մասին։ Այն օգնում է պարզել՝ ով է կազմել տվյալները, երբ, ինչպես և ինչ նպատակով։ Արտաքին աղբյուրի համար ստուգեք նաև ուսումնասիրված նյութն ու փորձի պայմանները։ [Sources · DATA-01, AI-01](../../SOURCES.md)

**Predict first.** A cited paper reports 198.2 MPa. Can you attribute that amount to the change at one position during heat treatment?

1. **Open the original.** Read [SCI-01, Results and Discussion, Figure 2(c)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/). Find “between the center and edge” in the paragraph and check the caption.
2. **Identify what varies.** Record the material, positions, treatment and quantity. Compare them with [SCI-02, Specifications Table, Data collection](https://pmc.ncbi.nlm.nih.gov/articles/PMC12830134/).
3. **Check the local data.** Open the [Project B data dictionary](../../projects/materials-analysis/data/README.md). Record which fields each paper could help you interpret and where the local numbers came from.

**Source-check prompt**

```text
Open the primary paper and inspect the figure caption and surrounding text.
Identify the material, conditions, units and both quantities compared.
Quote a short supporting phrase and give the section and URL. Decide whether
the passage supports a before/after change at one position. If you cannot
open it, say so and list what remains unverified. Keep synthetic data separate.
```

| Evidence | What varies | What the evidence supports |
|---|---|---|
| SCI-01 · Titanium | Center and edge after 600 °C for 1 h | Reported spatial difference of 198.2 MPa |
| SCI-02 · Two spring steels | Depth at 0.05 mm steps to 0.50 mm | A depth profile, with method uncertainty described separately |
| Project B · Synthetic plate | Treatment state at a fixed position along a line | Signed change for each complete pair |

**Prediction check.** SCI-01-ում երկու դիրքն էլ դիտարկվել են ջերմամշակումից հետո։ Մեկ դիրքի փոփոխությունը հաշվելու համար պետք է նաև նույն դիրքի սկզբնական արժեքը։ SCI-02-ում միլիմետրերով նշված է խորությունը։ Project B-ում այդ միավորով նշված է հեռավորությունը թիթեղի երկայնքով։ Նույն միավորը դեռ չի նշանակում, որ չափվել է նույն մեծությունը։ [Rejected attribution · X-01](../../SOURCES.md)

## 2. Validate the synthetic input

**CSV**-ն տեքստային աղյուսակ է։ Այս ֆայլում ստորակետը բաժանում է դաշտերը։ **Schema**-ն սահմանում է սյունակների անունները, հերթականությունը և արժեքների կանոնները։ **Key**-ն այստեղ տողը միարժեք որոշող դաշտերի զույգն է՝ թվային դիրքը և փուլը։ Փուլերը բաժանելուց հետո երկու խմբերը համադրում ենք միայն ըստ դիրքի։

| Field | Meaning and validation rule |
|---|---|
| `position_mm` | Position in millimetres (mm). Finite and nonnegative. |
| `treatment` | Exactly `before` or `after`. Each numeric position occurs at most once in a state. |
| `stress_MPa` | Signed stress in megapascals (MPa). Positive denotes tension. Zero is a reading. |
| `uncertainty_MPa` | Assigned standard uncertainty of this reading in MPa. Finite and nonnegative. |

**Measurement uncertainty**-ն նկարագրում է, թե ունեցած տեղեկության հիման վրա որքան են ցրված չափվող մեծությանը վերագրվող հնարավոր արժեքները։ **Standard uncertainty**-ն այդ անորոշությունն է՝ արտահայտված ստանդարտ շեղմամբ։ Այն նշանակում ենք `u` տառով։ Այս օրինակում յուրաքանչյուր `u` նախապես տրված է։ [VIM 2.26 · SCI-03](https://jcgm.bipm.org/vim/en/2.26.html)

**Units.** 1 mm = 0.001 m, իսկ 1 MPa = 1 000 000 Pa։ Եթե աղբյուրում լարումը 102 000 000 Pa է, ապա այն 102 MPa է։ Pa-ից MPa անցնելիս նույն գործակցով փոխարկեք նաև անորոշությունը։ Սյունակի վերնագիրը փոխելով՝ թիվը չեք փոխարկում։ Ծրագիրը մերժում է սխալ վերնագիրը։ Ճիշտ վերնագրի տակ սխալ մասշտաբով գրված թիվը կարող է անցնել ստուգումը։ [BIPM · SCI-06](../../SOURCES.md)

**Missingness**-ը տվյալների բացակայությունն է։ Այս ֆայլում `4,after,,` տողն ունի չորս դաշտ։ Երկու դատարկ դաշտերը միասին ցույց են տալիս, որ չափումը բացակայում է։ Եթե տողն ամբողջությամբ բացակայում է, դրա մասին կիմանաք մյուս փուլի դիրքերը համադրելիս։ Եթե դիրքը չկա երկու փուլում էլ, պետք է ունենալ նախատեսված դիրքերի առանձին ցանկ։

### Reproduce the inventory

1. **Set up an isolated run.** From the Learn2Prompt root, open a fresh shell. Keep this shell for the lesson. Save the printed path. Use a new output directory for each report.

   ```sh
   lab="$PWD/modules/07-data-workflows"
   cd projects/materials-analysis
   work=$(mktemp -d)
   echo "$work"
   export PYTHONDONTWRITEBYTECODE=1
   export MPLCONFIGDIR="$work/mpl" XDG_CACHE_HOME="$work/cache"
   python3 --version
   python3 -m venv "$work/venv"
   py="$work/venv/bin/python"
   "$py" -m pip install -r requirements.txt
   "$py" -m pip check
   raw=data/synthetic_stress.csv
   ```

   **Virtual environment**-ը Python-ի առանձնացված միջավայր է։ `requirements.txt`-ում `==` նշանը պահանջում է փաթեթի նշված տարբերակը։ Պահեք Python-ի և փաթեթների տարբերակները, հրամաններն ու մուտքային ֆայլը։ [Sources · SHIP-01, SHIP-02](../../SOURCES.md)

2. **Check the input and run the starter tests.** Compare the file with the [reference record](../../projects/materials-analysis/evidence/verification.md). **SHA-256**-ը ֆայլի բայթերից ստուգիչ արժեք հաշվարկելու եղանակ է։

   ```sh
   "$py" -c 'from hashlib import sha256
   from pathlib import Path
   print(sha256(Path("data/synthetic_stress.csv").read_bytes()).hexdigest())'
   cat "$raw"
   "$py" -m starter.analysis "$raw"
   "$py" -m unittest discover -s starter/tests -v
   ```

   **Observed inventory** · Python 3.12.14, four starter tests passed.

   ```text
   Synthetic dataset
   before: 6 rows, 6 measured, 0 blank
   after: 6 rows, 5 measured, 1 blank
   ```

   Երկու փուլում էլ կա վեց տող։ Վերջնական փուլում կա ընդամենը հինգ չափում։ Համընկնող ֆայլերի ստուգիչ արժեքը դեռ չի հաստատում հաշվարկի ճշտությունը։

3. **Test a malformed copy.** Predict the result for a populated stress with no uncertainty. Keep the original file intact.

   ```sh
   head -n 1 "$raw" > "$work/partial.csv"
   printf '2,after,102,\n' >> "$work/partial.csv"
   code=0
   "$py" -m solution.analysis "$work/partial.csv" --out "$work/bad" || code=$?
   echo "$code"
   test ! -e "$work/bad" && echo "No report"
   ```

   **Observed rejection** — `error: line 2: invalid uncertainty_MPa`, exit 1, no report. Ստուգեք [source CSV](../../projects/materials-analysis/data/synthetic_stress.csv)-ի համապատասխան տողը։ 2 mm դիրքի վերջնական չափման անորոշությունը 4 MPa է։ Օրինակը կրկնելիս օգտագործեք ամբողջական բնագիրը։ Անհայտ անորոշությունը զրոյով փոխարինելը հիմնավորում է պահանջում։

[CSV reader](../../projects/materials-analysis/measurements.py)-ում `load`-ը ստուգում է `csv.reader`-ի տված դաշտերի քանակը։ `number`-ը մերժում է անվերջությունն ու `NaN`-ը՝ թվային արժեք չներկայացնող նշումը։ `DictReader`-ը կարճ տողը կարող է լրացնել `None`-ով։ [DATA-02, DATA-05, DATA-06](../../SOURCES.md)

## Worked example 1 · Match by position and verify the report

**Predict first.** The second `before` row is `2,before,132,4`. The second `after` row is `0,after,112,3`. A later row is `2,after,102,4`. Which subtraction measures the change at 2 mm?

**Vague prompt**

```text
Compare the stress readings and tell me whether the treatment worked.
```

**Illustrative flawed AI response** · Reconstructed for this synthetic case

> I paired the rows in order. At 2 mm the stress fell by 20 MPa. I used zero for the blank, so all six positions have a result. The treatment works.

**Prediction check.** `112 − 132 = −20 MPa` հաշվարկում վերջնական արժեքը 0 mm դիրքից է։ 2 mm դիրքի ճիշտ արժեքներն են 132 և 102 MPa։ **Signed change**-ը նշանով փոփոխությունն է՝ `Δ = after − before`։ Այս դիրքի համար ստանում ենք `102 − 132 = −30 MPa`։ Բացասական նշանը ցույց է տալիս, որ վերջնական արժեքը փոքր է սկզբնականից։

**Revised prompt** · Use the same synthetic file. Give a live agent the actual paths and an unused output directory, or evaluate the supplied report offline.

```text
Read data/README.md and data/synthetic_stress.csv in Project B. Preserve
the originals. Record provenance, units, sign convention and validation
rules. Show the two source rows at 2 mm and calculate after minus before
by hand. Pair by numeric position across states and retain their union.
Keep measured zero. Leave each unavailable value and its delta blank.
Run the starter, report command and both test suites if you have access.
Show the comparison CSV, chart labels, missing positions, pair count,
sum and equally weighted mean of complete changes. Check a positive change.
Explain what each uncertainty bar means. Label the findings synthetic.
State one limitation and list any checks you could not execute.
```

1. **Trace the join.** Inspect [`match` and `Pair.delta`](../../projects/materials-analysis/solution/analysis.py). Find the union of position keys and the two lookups.

   ```python
   positions = sorted(before.keys() | after.keys())
   return [Pair(x, before.get(x), after.get(x)) for x in positions]
   ```

   **Union**-ը ներառում է առնվազն մեկ փուլում հանդիպող բոլոր դիրքերը։ Նույն `x`-ը որոշում է երկու արժեքն էլ։ **Complete pair**-ի դեպքում երկուսն էլ կան։ Թե՛ բացակա տողը, թե՛ բացակա չափումը հաշվարկում տալիս են `None`։ Սկզբնական ֆայլը պահեք, որպեսզի հետագայում տարբերեք այս պատճառները։

   **Transfer to pandas.** Աղյուսակների միավորումը կոչվում է **join**։ pandas-ում `how="outer"`-ը պահպանում է երկու կողմերի բանալիները, `validate="one_to_one"`-ը ստուգում է եզակիությունը։ `indicator=True`-ը ցույց է տալիս, թե որ կողմերում է տողը հայտնվել։ 4 mm դիրքի տողը երկու կողմում էլ կա։ Ստուգեք նաև չափման դաշտը։ Project B-ն այս գործողությունը կատարում է Python-ի բառարաններով։ [Source · DATA-03](../../SOURCES.md)

2. **Generate the synthetic report and inspect all three files.** Open `stress.png` in the printed report directory. The [illustrated reading guide](../../handbooks/assets/07-reading.md) includes the reference chart.

   ```sh
   "$py" -m solution.analysis "$raw" --out "$work/report"
   cat "$work/report/comparison.csv"
   cat "$work/report/interpretation.md"
   "$py" -m unittest discover -s solution/tests -v
   ```

   **Observed result** — `Synthetic dataset: 6 positions, 5 matched pairs.` Seven report tests passed. [Comparison](../../projects/materials-analysis/report/comparison.csv) · [Chart](../../projects/materials-analysis/report/stress.png) · [Interpretation](../../projects/materials-analysis/report/interpretation.md)

3. **Recalculate from the synthetic CSV.** Cover the last column. Check each sign before adding. A dash marks an empty cell in the exported file.

   | Position (mm) | Before (MPa) | After (MPa) | Δ (MPa) |
   |---:|---:|---:|---:|
   | 0 | 148 | 112 | −36 |
   | 2 | 132 | 102 | −30 |
   | 4 | 115 | — | — |
   | 6 | 88 | 93 | +5 |
   | 8 | 84 | 70 | −14 |
   | 10 | 72 | 64 | −8 |

   **Paired mean**-ը ամբողջական զույգերի փոփոխությունների միջինն է։ Յուրաքանչյուր զույգին նույն կշիռն ենք տալիս։ Գումարը `−36 − 30 + 5 − 14 − 8 = −83 MPa` է։ Հինգ զույգի միջինը `−83 / 5 = −16.60 MPa` է։ 4 mm դիրքի 115 MPa արժեքը պահպանվում է աղյուսակում։ Այն միջինին չի մասնակցում։ Եթե զույգ չկա, միջինը որոշված չէ։

4. **Run an independent check.** Use [audit.py](audit.py) after validation. It reads the raw rows again, searches each state separately and compares every exported value. It imports no Project B code.

   ```sh
   "$py" "$lab/audit.py" "$raw" "$work/report/comparison.csv"
   ```

   ```text
   Synthetic check: 6 positions, 5 pairs.
   Sum = -83 MPa. Mean = -16.60 MPa.
   ```

   Այս ստուգումը նախատեսված է մոդուլի երկու փոքր աղյուսակների համար։ Այն թվերը կարդում է տասնորդական տեսքով։ Ծրագրի սխալը ավելի հեշտ է նկատել, երբ սպասվող պատասխանը ստանում եք առանձին հաշվարկից։ [Why the denominator matters](../../handbooks/assets/07-transfer.md)

### Evaluate the prompt response

Use the same input. Award one point per complete evidence row. Record any checks left undone.

| Check | Flawed response | Required evidence from a synthetic run |
|---|---:|---|
| Identity and sign | 0 | Two 2 mm rows, −30 MPa and +5 MPa at 6 mm |
| Missingness | 0 | 4 mm retains 115 MPa, two empty output cells |
| Aggregation | 0 | Five complete pairs, −83 MPa total, −16.60 MPa mean |
| Interpretation | 0 | Synthetic label, individual uncertainty bars and a limit on the claim |

**Decision.** Վերակազմված պատասխանի միավորը 0/4 է։ Վերանայված prompt-ը գնահատեք իրական պատասխանով։ Առանձնացրեք ձեր կատարած ստուգումները։

## Worked example 2 · Separate uncertainty, spread and missingness

**Predict first.** Both 2 mm readings have `u = 4 MPa`. Does their difference have zero uncertainty? Can the blank at 4 mm be drawn as a larger error bar?

**Check the upper panel.** **Error bar**-ը կետի շուրջ գծված հատված է։ Այստեղ դրա կենտրոնից մինչև յուրաքանչյուր ծայրը մեկ `u` է։ 2 mm դիրքում սկզբնական կետը 132 MPa է, ծայրերը՝ 128 և 136 MPa։ Վերջնական կետը 102 MPa է, ծայրերը՝ 98 և 106 MPa։ Matplotlib-ի `yerr`-ին տրված է 4։ Գծիկի ամբողջ երկարությունը 8 MPa է։ Առանց բաշխման մասին լրացուցիչ տեղեկության այդ սահմաններին ծածկման հավանականություն մի վերագրեք։ [Sources · DATA-04, SCI-04](../../SOURCES.md)

**Check the positions.** **Spatial spread**-ը տարբեր դիրքերի արժեքների ցրվածությունն է։ Այն նկարագրելու պարզ եղանակը **range**-ն է՝ մեծագույն և փոքրագույն արժեքների տարբերությունը։ Վեց սկզբնական արժեքների համար այն `148 − 72 = 76 MPa` է։ Այս հաշվարկը համեմատում է տարբեր դիրքեր։ 2 mm դիրքի մեկ չափման անորոշությունը դրանից ստանալ չենք կարող։

**Check the gap.** 4 mm դիրքում վերջնական արժեքը բացակայում է։ Չկա կետ, որի շուրջ կարելի է գծել անորոշության հատված։ Եթե դատարկ վանդակը փոխարինենք զրոյով, կստանանք հորինված `0 − 115 = −115 MPa` փոփոխություն։

### Advanced check · What does the difference inherit?

**Correlation coefficient**-ը երկու գնահատականների գծային կապը բնութագրող թիվ է՝ `−1`-ից մինչև `+1`։ Այն նշանակում ենք `r` տառով։ Եթե նույն սարքի ընդհանուր շեղումը երկու արդյունքի վրա էլ ազդում է նույն ուղղությամբ, հանելիս այդ ազդեցությունը կարող է մասամբ չեզոքանալ։ Այս սինթետիկ ֆայլը սարքի կամ ընդհանուր շեղման մասին տեղեկություն չի տալիս։

**Combined standard uncertainty**-ն հաշվարկված արդյունքի ստանդարտ անորոշությունն է։ Նշենք վերջնական և սկզբնական արժեքները `a` և `b`։ Նրանց ստանդարտ անորոշություններն են `u(a)` և `u(b)`։ `Δ = a − b` հաշվարկում գործակիցներն են +1 և −1։ Դրանց արտադրյալը −1 է։ Այդ պատճառով համատեղ փոփոխությունը հաշվի առնող անդամը հանվում է։ [GUM 5.2, equation (16) · SCI-05](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf)

```text
u(Δ)² = u(a)² + u(b)² − 2 × r × u(a) × u(b)
At 2 mm, u(Δ)² = (32 − 32 × r) MPa²
```

1. **Assume zero correlation for illustration.** With `r = 0`, calculate `√32 ≈ 5.66 MPa`. [NIST · SCI-04](https://physics.nist.gov/cuu/Uncertainty/combination.html)
2. **Change only the assumption.** With `r = 0.5`, calculate `√16 = 4 MPa`. Compare the [three scenarios](../../handbooks/assets/07-evidence.md).
3. **State the limit.** Retain `Δ = −30 MPa`. Report the assumed `r` with each scenario. Check that the lower panel displays no uncertainty estimate for the difference.

**Prediction check.** Նույն մեծության երկու անորոշություններ ունենալը դեռ չի որոշում `r`-ը։ Հինգ տարբեր դիրքերի լարումների կապն էլ չի տալիս մեկ դիրքի երկու չափման սխալների կապը։ Այստեղ `u(Δ)`-ի միակ հիմնավորված թվային արժեքը հայտնի չէ։ Պետք է պարզել՝ չափումներն ինչ պայմաններում են կատարվել, և անորոշության որ աղբյուրներն են ընդհանուր։

**Example interpretation · Synthetic data**

> Five of six synthetic positions have complete pairs. The equally weighted mean change is −16.60 MPa. Four changes are negative and one is positive. The 4 mm position lacks a final reading. The upper bars show ±1 assigned standard uncertainty per reading. The data do not establish a treatment effect in a real material.

## 3. Recover from common mistakes

| Observation | Check and recovery |
|---|---|
| Two rows at the same numeric key | Compare `2` and `2.0` within the same state. Recover the intended row from the source record. |
| A value at 4 mm appears in the lower panel | Inspect the final reading and undo any automatic zero fill. |
| A negative mean hides an increase | Inspect 6 mm and report the sign counts alongside the mean. |
| The report directory already exists | Keep the previous files. Choose a fresh `--out` path and record it. |
| A precise probability appears above a bar | Ask for the distribution, the meaning of the bar and the source for those assumptions. |

### Check the failure messages

Use a new two-line file for each probe. Predict which inputs will pass. These are deliberately malformed synthetic rows.

```sh
for row in '2,after,102' '2,after,,4' '2,after,102,-4' '2,after,NaN,4'
do
    head -n 1 "$raw" > "$work/probe.csv"
    printf '%s\n' "$row" >> "$work/probe.csv"
    code=0
    "$py" -m solution.analysis "$work/probe.csv" --out "$work/rejected" || code=$?
    test ! -e "$work/rejected" && echo "Exit $code, no report"
done
```

**Observed failures** — All four exited 1 without a report. Each message identified line 2.

| Synthetic row | Reason returned by the reader |
|---|---|
| `2,after,102` | `expected four fields` |
| `2,after,,4` | `invalid stress_MPa` |
| `2,after,102,-4` | `negative uncertainty` |
| `2,after,NaN,4` | `non-finite stress_MPa` |

Առաջին դեպքում բացակայում է ամբողջ դաշտը։ Երկրորդում չորս դաշտերն էլ կան, բայց լրացված է միայն անորոշությունը։ Վերջին երկու դեպքերում դաշտերի քանակը ճիշտ է։ Անհրաժեշտ է ստուգել նաև թվային արժեքները։

## Practice

1. [07-G · Build and verify a synthetic chart](../../exercises/07-G.md)
2. [07-I · Audit a second synthetic scan](../../exercises/07-I.md)
3. [07-Q · Quiz](../../exercises/07-Q.md)

[One-page summary](summary.md) · [Source register](../../SOURCES.md) · [Roadmap](../../ROADMAP.md)
