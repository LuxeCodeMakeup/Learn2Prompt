# Which task did Aram finish?

**Predict first.** Ani adds `Review notes` twice. Both tasks start in `todo`. The faulty copy sends each status change to the highest ID with the same title. After `status 1 doing`, write the status of each ID in both versions.

![Owner and status of each ID after every command in two copies of the tracker](09-ids.svg)

**Figure 1.** Project A · Original illustration of the [handoff check](../../capstone/check_handoff.py) with two fictional tasks. Each cell shows the owner and status after the command.

1. **Check the first change.** Ճիշտ տարբերակում առաջին առաջադրանքի վիճակը դառնում է `doing`։ Սխալ պատճենում ծրագիրն ընտրում է նույն վերնագրով երկու տողերից այն տողը, որի նույնացուցիչն ավելի մեծ է։ Ուստի երկրորդ առաջադրանքի վիճակն է դառնում `doing`։
2. **Follow ID 1.** Երկու տարբերակում էլ `assign` հրամանը փոխում է առաջին առաջադրանքի պատասխանատուին։ Ճիշտ տարբերակում Արամը ստանում է արդեն սկսված աշխատանքը։ Սխալ պատճենում այդ աշխատանքը դեռ `todo` վիճակում է։
3. **Read the last two rows.** Երկու տարբերակում էլ ավարտված է մեկ առաջադրանք։ Սխալ պատճենում ավարտված է նշված Անիի առաջադրանքը։ Եթե Անին կարդա միայն իր ցուցակը, կարող է կարծել, որ այլևս անելիք չունի։

## Choose a test that exposes the fault

**Predict again.** Start over. Change only the status of ID 2 to `doing`. Will this test expose the faulty selection?

**Answer** — No. Both versions select ID 2. Repeat on fresh data with ID 1 and compare both saved rows.

Այս անգամ հրամանում գրված թիվը և `MAX(id)` արտահայտության արժեքը համընկնում են։ Երկուսն էլ 2 են։

[Illustrative patch](../../capstone/duplicate-title.patch) · [Worked submission](../../capstone/worked.md) · [Guided exercise](../../exercises/09-G.md)
