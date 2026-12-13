# Read two package checks beside two reports

![A passing package check accompanies both a failed and a successful report](08-rebuild.svg)

**Figure 1.** Project B · Original diagram of two attempts with the same synthetic CSV, interpreter and report command.

**Predict first.** You receive only the middle column. Can you tell which run produced `stress.png`? Name the smallest extra observation you need.

1. **Read the first row.** Նոր միջավայրում `pip check`-ը վերադարձրել է 0։ Այս պահին ստուգված փաթեթների միջև անհամատեղելիություն չի հայտնաբերվել։ Բայց պատկերը ստեղծելու գործողությունն ավարտվել է 1 կոդով։ Սխալի վերջին տողը նշում է բացակայող փաթեթի անունը։
2. **Follow the arrow.** Տեղադրումը կատարվել է նույն միջավայրում՝ նախագծի ֆայլից։ Այդպես երկրորդ փորձի համար փոխվել է փաթեթների կազմը։ Մուտքային աղյուսակը և նախատեսված ելքի ուղին նույնն են։
3. **Read the second row.** Գործարկումը ստեղծել է երեք ֆայլ։ Նկարը բացեք հենց նոր պանակից։ Համեմատեք 2 mm դիրքի կետը `comparison.csv` աղյուսակի նույն տողի հետ։ Երկու տեղում էլ փոփոխությունը −30 MPa է։

**Answer** — Check for the PNG in a previously absent output folder after the run. Verify its data against the CSV before accepting the report.

## What the first failure left behind

Ծրագիրը հաշվետվության ֆայլերը նախ պատրաստում է ժամանակավոր պանակում։ [publish()](../../projects/materials-analysis/solution/analysis.py) ֆունկցիան այդ պանակի անունը փոխում է միայն բոլոր երեք ֆայլերը ստեղծելուց հետո։ Ուստի առաջին փորձից հետո `my-report` պանակ չկար։ Հաջորդ փորձի համար հնարավոր էր նույն անունն օգտագործել։

[Requirements](../../projects/materials-analysis/requirements.txt) · [Report tests](../../projects/materials-analysis/solution/tests/test_analysis.py) · [Source register · SHIP-01, SHIP-02, SHIP-10](../../SOURCES.md)
