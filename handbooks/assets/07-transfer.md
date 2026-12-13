# Which average answers the question?

**Predict first.** A spreadsheet averages every nonblank cell in each state and subtracts the two means. Does this reproduce the mean of the paired changes?

![Synthetic stress values and counts by position. Using all measured values gives −18.30 MPa. Matching five positions gives −16.60 MPa.](07-pairs.png)

**Figure 2.** Original calculation from the synthetic Project B CSV. Each column represents one position. The highlighted 4 mm column contributes only to the first before mean.

## Recalculate both results

1. **Use all available readings.** Վեց սկզբնական արժեքների գումարը 639 MPa է։ Միջինը 639 / 6 = 106.50 MPa է։ Հինգ վերջնական արժեքների միջինը 441 / 5 = 88.20 MPa է։ Երկու միջինների տարբերությունը −18.30 MPa է։
2. **Hold the positions fixed.** Սկզբնական գումարից հանեք 4 mm դիրքի 115 MPa արժեքը։ Մնաց 524 MPa։ Նույն հինգ դիրքերի սկզբնական միջինը 524 / 5 = 104.80 MPa է։ Այժմ ստանում ենք 88.20 − 104.80 = −16.60 MPa։
3. **Explain the difference.** Երկրորդ դեպքում երկու գումարն էլ բաժանված է հինգի։ Կարող ենք նախ հանել գումարները և հետո բաժանել՝ (441 − 524) / 5։ Առաջին դեպքում տարբեր են և՛ դիրքերի կազմը, և՛ բաժանարարը։

**Decision** — Report −16.60 MPa for the five matched synthetic positions. Keep the 4 mm reading visible in the table.

Չգիտենք, թե որքանով կփոխվեր միջինը, եթե առկա լիներ վեցերորդ զույգը։ Բացակայության պատճառը ֆայլում նշված չէ։ Անբավարար տվյալները լրացնելուց առաջ պետք է պարզել պատճառը և հիմնավորել լրացման եղանակը։

[Raw synthetic data](../../projects/materials-analysis/data/synthetic_stress.csv) · [Plot source](../../modules/07-data-workflows/plot_notes.py) · [Independent check](../../modules/07-data-workflows/audit.py)
