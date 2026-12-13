# Trace a correction through history

**Predict first.** After the reversal, how many commits will Aram see only on `units`? How many files will the pull request propose changing?

![A two-parent merge, a unit error, an independent reviewer note and a reversal](05-history.svg)

**Figure 2.** Original diagram of the seven commits in the disposable lab after Worked Example 2. Read left to right. [GIT-05, GIT-12, GH-02](../../SOURCES.md)

**Read the two paths.** Արամի `A` գրանցումը պահում է տվիչի նշումը։ Անիի `U` գրանցումն ավելացնում է միավորը։ Նրանց գրանցումներն ունեն նույն նախորդը՝ `S`։ Միաձուլման `M` գրանցումն ունի երկու նախորդ՝ `U` և `A`։

**Find the base.** Վերջում `A`-ն հասանելի է երկու ճյուղերի պատմությունից։ Ուստի առաջարկը կարդալիս սկզբնական կետը `A`-ն է։ Եթե համեմատեք `S`-ի հետ, կարող եք կարծել, թե տվիչի նշումն էլ է այս առաջարկով առաջին անգամ ավելանում։

**Count separately.** `X`-ը փոխում է միավորը։ `R`-ը ավելացնում է ստուգողի անունը։ `V`-ն չեզոքացնում է `X`-ի ազդեցությունը։ Բոլոր գրանցումները դեռ կան։ Միայն վերջնական ֆայլերը համեմատելիս սխալ միավորն արդեն չեք տեսնի։

| Question | Evidence from Aram’s copy | Answer |
|---|---|---|
| Which commits are unique to the proposal? | `git log --oneline origin/main..origin/units` | Five · U, M, X, R, V |
| What does the proposal change? | `git diff --name-only origin/main...origin/units` | Two files · `review.txt`, `task.csv` |

**Transfer.** Compare the two observations with a correction in a physics report. Keep the reason for the correction in history. Check the published unit directly in the final table.

[Recovery drill](05-evidence.md) · [Independent exercise](../../exercises/05-I.md)
