# Test the correlation assumption

**Predict first.** Keep the synthetic change at −30 MPa. If both readings shift upward together by the same amount, how does that shared shift affect their difference?

![Synthetic 2 mm pair. Standard uncertainty of change falls from 6.93 to 5.66 to 4.00 MPa as the assumed correlation moves from −0.5 to 0 to +0.5.](07-correlation.png)

**Figure 3.** Original scenarios for the synthetic 2 mm pair. Each point on the curve assumes a value of `r`. The CSV supplies the two individual standard uncertainties.

**Answer.** Երկու թվին էլ ավելացնենք 3 MPa։ Կստանանք (102 + 3) − (132 + 3) = −30 MPa։ Ընդհանուր հավելումը հանելիս վերացավ։ Այս օրինակը ցույց է տալիս, թե ինչու դրական կապի դեպքում տարբերության անորոշությունը կարող է փոքրանալ։

## Check the curve

| Assumed r | Calculation for u(Δ) in MPa | Conditional result |
|---:|---|---:|
| −0.5 | √(32 + 16) | 6.93 MPa |
| 0 | √32 | 5.66 MPa |
| +0.5 | √(32 − 16) | 4.00 MPa |

Հորիզոնական առանցքի վրա տրված են ենթադրություններ։ Դրանք չափումներից չեն ստացվել։ Ուղղահայաց առանցքը ցույց է տալիս անորոշությունը յուրաքանչյուր ենթադրության դեպքում։ Ոչ մի սցենար ընտրելու հիմք չունենք։ Նոր փորձի համար պարզեք՝ որ սարքավորումն է օգտագործվել, և չափաբերման որ ուղղումներն են ընդհանուր։

**Rebuild Figures 2 and 3.** In the lesson shell, choose a fresh output path.

```sh
"$py" "$lab/plot_notes.py" "$work/figures"
```

[Plot source](../../modules/07-data-workflows/plot_notes.py) · [NIST · Simplified forms](https://physics.nist.gov/cuu/Uncertainty/combination.html) · [GUM · 5.2.2, equation (16)](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf)
