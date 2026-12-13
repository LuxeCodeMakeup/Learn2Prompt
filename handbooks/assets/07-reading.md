# Read the two panels together

![Synthetic residual stress in MPa at six positions in mm. The lower panel has five signed changes and no pair at 4 mm.](../../projects/materials-analysis/report/stress.png)

**Figure 1.** Project B · Synthetic teaching data. The upper bars extend one assigned standard uncertainty above and below each reading. The lower stems connect each signed change to zero.

**Predict first.** Which position has the lowest final stress? Which position has the largest decrease?

1. **Find the lowest square.** Նարնջագույն քառակուսին ցույց է տալիս վերջնական արժեքը։ Ամենացածր քառակուսին 10 mm դիրքում է՝ 64 MPa։ Այդ դիրքում սկզբնական լարումը 72 MPa էր։ Հետևաբար փոփոխությունը −8 MPa է։
2. **Find the most negative change.** Ներքևի ամենացածր կետը 0 mm դիրքում է՝ 112 − 148 = −36 MPa։ Ամենափոքր վերջնական արժեքն ու ամենամեծ նվազումը տարբեր դիրքերում են։
3. **Read the exception.** 6 mm դիրքում քառակուսին շրջանից վեր է։ Ներքևի կետն էլ զրոյից վեր է՝ 93 − 88 = +5 MPa։ Ստորին գիծը միացնում է կետը զրոյին։ Այն անորոշություն չի ցույց տալիս։
4. **Check the gap.** 4 mm դիրքում միայն շրջան կա։ Դրան համապատասխանում է 115 MPa լարում և 3 MPa ստանդարտ անորոշություն։ Վերջնական կետի բացակայությունը բացատրում է ներքևի `No pair` նշումը։

[Figure code](../../projects/materials-analysis/solution/analysis.py) · [Synthetic input](../../projects/materials-analysis/data/synthetic_stress.csv) · [Comparison CSV](../../projects/materials-analysis/report/comparison.csv)
