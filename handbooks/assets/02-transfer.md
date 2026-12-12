# When “best” changes the calculation

![Two rankings of the same synthetic stress readings](rank.svg)

**Figure 2.** Learn2Prompt, Project B. Synthetic teaching data. Bar lengths show two different measures in MPa. A missing after reading excludes the 4 mm position from both rankings.

**Read the left panel.** Վերջնական լարման ամենափոքր արժեքը փնտրելիս ընտրեք ամենակարճ սյունը։ Այն 10 mm դիրքինն է՝ 64 MPa։ Այս ընտրության համար սկզբնական արժեքները չեն օգտագործվում։

**Read the right panel.** Փոփոխության մեծությունը գնահատելիս սկզբնական լարումից հանեք վերջնականը։ Ամենամեծ նվազումը 0 mm դիրքում է՝ 148 − 112 = 36 MPa։ 6 mm դիրքի սյունը հասնում է −5 MPa-ի։ Այնտեղ լարումն աճել է։ Նույն տվյալների համար հարցի ձևակերպումը փոխեց ընտրված դիրքը։

**Prompt repair.** “Best” բառը փոխարինեք համեմատվող մեծության անվամբ։ Նշեք միավորը, հանման կարգը և բացակայող արժեքների կանոնը։ Ապա հաշվեք մեկ պատասխան ձեռքով։ Եթե prompt-ը վերադարձնում է 10 mm ամենամեծ նվազման համար, ստուգեք՝ արդյոք այն պարզապես ընտրել է ամենափոքր վերջնական լարումը։
