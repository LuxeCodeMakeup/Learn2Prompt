# Read the errors behind the score

![Per-case outcomes for the two illustrative prompts](scores.svg)

**Figure 1.** Exact-match scoring of the four illustrative responses printed in Worked Example 2. A check is one matching output. A cross is one mismatch.

**Case B · Selection error.** V1-ի պատասխանում երկու առաջադրանքն էլ Արամինն են։ Սխալը հայտնաբերվում է, երբ ստուգում ենք նաև կարգավիճակը։ Եթե միայն ստուգենք՝ անունը ճի՞շտ է, երկու տարբերակներն էլ կարող են անցնել այդ ստուգումը։

**Case C · Missing identity.** Եթե տվյալներում բացակայում է հարցնողի անունը, ճիշտ պատասխանը կարող է լինել տեղեկություն խնդրելը։ Ընդունման չափանիշում նախապես ամրագրեք նման դեպքի ելքը։ Այստեղ դա `ASK_OWNER` նշումն է։

**Case D · Missing decision rule.** Երբ հարցումը վերաբերում է ամբողջ թիմին, անհատի անունը պետք չէ։ V2-ի կանոնը պահանջում է անուն և վերադարձնում է `ASK_OWNER`։ Այս դեպքը ստուգում է աշխատանքի իմաստը։ Այն չի ուղղվի պարզապես ելքի ձևաչափը խստացնելով։

## A check on unseen input

**Predict.** Suppose Ani's only task changes from `doing` to `done`. For “List Ani's open tasks,” would you expect `NONE` or `ASK_OWNER`?

**Answer.** Հարցնողը նշել է Անիին։ Ընտրությունն արդեն սահմանված է, բայց բաց առաջադրանք չկա։ Ակնկալվող ելքը `NONE` է։ Այս նոր դեպքը փորձարկում է այն կանոնը, որը սկզբնական չորս հարցումներից ոչ մեկը չէր ստուգում։

**Interpretation limit.** 1/4-ից 3/4 փոփոխությունը նկարագրում է ձեռնարկում տրված պատասխանները։ Նոր մոդելի կամ նոր խնդրի համար նույն արդյունքը կանխատեսելու հիմք չկա։ Կենդանի փորձի դեպքում պահեք մոդելի անունը, մուտքը և չխմբագրված ելքը։
