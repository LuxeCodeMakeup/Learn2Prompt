# Read both changes to the same file

**Predict first.** The file in Ani’s editor ends in `(mN)`. What will a teammate see if Ani runs a plain commit and pushes the resulting `units` branch now?

![HEAD, staged and working versions of the title through two edits](05-states.svg)

**Figure 1.** Original diagram of the fictional task in Module 05, section 2. Each cell shows the end of the title. The other fields stay fixed. [GIT-01–02, GIT-09](../../SOURCES.md)

1. **Edit.** Անին առաջին անգամ ավելացնում է `N` նշումը։ Աջ սյունակում տեքստը փոխվել է։ Մյուս երկու տեղում դեռ սկզբնական տարբերակն է։
2. **Stage.** Անին ընտրում է նոր տարբերակը։ Հիմա աշխատանքային ֆայլն ու index-ը համընկնում են։ Այս պահին `git diff`-ի ելքը դատարկ է, բայց `git diff --staged`-ում միավորի ավելացումը երևում է։
3. **Edit again.** Անին աշխատանքային ֆայլում գրում է `mN`։ Ընտրված տողը մնում է նախկինը։ Ուստի `git status --short`-ը նույն ֆայլի համար ցույց է տալիս երկու `M`։

## Check the prediction

**Answer** — The shared commit contains `(N)`. Ani’s local file still contains `(mN)`.

Եթե Արամը կարդում է ուղարկված գրանցումը, նա տեսնում է ընտրված տողը։ Եթե Անին իր պանակում թեստ է գործարկում, թեստը կարող է կարդալ աշխատանքային ֆայլը։ Հետևաբար գրանցումից առաջ ճշտեք՝ որ տարբերակի վրա եք ստուգել արդյունքը։

**Transfer.** A teammate reports an empty `git diff`. Request `git status --short` and `git diff --staged`. Name one reason why the first command alone cannot prove that the next commit is empty.

[Lesson](../../modules/05-git-collaboration/README.md) · [Follow the history](05-transfer.md)
