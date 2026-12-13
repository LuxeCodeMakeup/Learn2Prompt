# Remove one pair and count again

**Predict first.** Five signed changes sum to −83 MPa. At 6 mm, stress rises from 88 to 93 MPa. Cover the right side of the figure. Write the sum, count and mean after omitting this pair.

![Five signed changes, one missing final value and the means with and without the 6 mm pair](09-omission.svg)

**Figure 2.** Project B · Original chart from the [synthetic CSV](../../projects/materials-analysis/data/synthetic_stress.csv). Each bar starts at zero. A bar to the left shows a decrease.

1. **Check the direction.** Յուրաքանչյուր դիրքում վերջնական արժեքից հանեք սկզբնականը։ 6 mm դիրքում տարբերությունը 93 − 88 = +5 MPa է։ Միայն այս դիրքում է լարումն աճել։
2. **Count the bars.** 4 mm դիրքում սկզբնական արժեքը 115 MPa է։ Վերջնական արժեքը բացակայում է։ Այդ դիրքի համար տարբերություն հաշվել չենք կարող։ Մնում է հինգ զույգ։ Դրանց տարբերությունների միջինը −83 / 5 = −16.60 MPa է։
3. **Uncover the result.** Դուրս թողեք 6 mm դիրքի զույգը։ Գումարը դառնում է −83 − (+5) = −88 MPa։ Ստուգեք այն՝ գումարելով մնացած չորս տարբերությունները՝ −36 − 30 − 14 − 8 = −88 MPa։ Երկու դեպքում էլ միջինը −88 / 4 = −22.00 MPa է։

**Check the shift.** How far did the mean move? Did it cross zero?

**Answer** — The mean fell by 5.40 MPa. Both means are negative.

Երկու միջինների տարբերությունը −22.00 − (−16.60) = −5.40 MPa է։ Բացասական նշանը ցույց է տալիս փոփոխության ուղղությունը։ Բացարձակ արժեքը՝ 5.40 MPa, ցույց է տալիս փոփոխության չափը։

**Next omission.** To omit 8 mm next, which pair must you put back first? How many pairs should remain?

**Answer** — Restore 6 mm, then omit 8 mm. Four complete pairs remain.

Ամեն անգամ սկսեք նույն հինգ զույգից։ Եթե երկրորդ անգամ դուրս թողնեք ևս մեկ զույգ՝ առանց նախորդը վերադարձնելու, կչափեք երկու դիրքի համատեղ ազդեցությունը։

[Paired values](../../projects/materials-analysis/report/comparison.csv) · [Independent brief](../../capstone/independent.md) · [Source register · CAP-02, CAP-03](../../SOURCES.md)
