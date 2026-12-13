# Module 05 · Git and GitHub collaboration

**Prerequisite** — [Module 04](../04-coding-agent/README.md), Git 2.32+, Python 3.12 with SQLite, a POSIX shell and `mktemp`. No GitHub account is needed.\
**Study time** — 100 minutes. Lesson and illustrated notes 50, guided exercise 20, independent exercise 20, quiz 5, summary 5.\
**Prompting skill** — Ask for a review of a specific change. Supply the two versions, the facts to preserve and the checks that would justify acceptance.

## Overview and learning objectives

Անին ուժի տվիչի անվան կողքին գրում է չափման միավորը։ Արամը նույն տողում ավելացնում է տվիչի նշումը։ Թիմին երկուսն էլ պետք են։ Ինչպե՞ս ստուգել, որ Արամն իր պատճենում կտեսնի համաձայնեցված տողը։

- Predict which file version a commit will record and verify the prediction.
- Resolve a conflict in two copies of [Project A](../../projects/assignment-tracker/README.md). Prove that both changes survive.
- Reverse one shared change, preserve a later edit and inspect the history.
- Draft a pull request and assess an AI review against the proposed diff.

## 1. Identify the version under review

**Git**-ը ֆայլերի տարբերակները գրանցող գործիք է։ **Working tree**-ն ֆայլերի աշխատանքային պատճենն է։ **Index**-ը կամ **staging area**-ն պահում է հաջորդ գրանցման համար ընտրված տարբերակները։ **Stage** նշանակում է ընտրել տվյալ պահի տարբերակը։ **Commit**-ը նախագծի այդ վիճակի գրանցումն է տեղային պատմության մեջ։ Յուրաքանչյուր գրանցում ունի իր նույնացուցիչը՝ **ID**։

**Branch**-ը ճյուղ է՝ անունով հղում դեպի գրանցում։ Նոր գրանցման հետ ընթացիկ ճյուղի հղումը տեղափոխվում է։ Մեր փորձում **HEAD**-ը ցույց է տալիս ընթացիկ ճյուղը։ **Remote**-ը մեկ այլ պահոց է։ Թիմի ընդհանուր պահոցը տեղային պանակում է։ **GitHub**-ը պահոցներ տեղադրելու և փոփոխություններ քննարկելու առցանց ծառայություն է։

**Diff**-ը երկու տարբերակների միջև փոխված տողերի ցանկն է։ Նախ ընտրեք՝ որ տարբերակներն եք համեմատում։

| If the question is… | Compare | Command |
|---|---|---|
| What changed after staging? | Index → working file | `git diff` |
| What would a plain commit record? | HEAD → index | `git diff --staged` |
| Which files need attention? | Status of each path | `git status --short` |

**Read the signs.** `-` նշանով տողը հին տարբերակից է։ `+` նշանով տողը նոր տարբերակից է։ Եթե նոր ֆայլի կողքին տեսնում եք `??`, Git-ը դեռ չի հետևում այդ ֆայլին։ Սովորական `git diff`-ում դրա բովանդակությունը չեք տեսնի։ [Full operation map](summary.md)

[Source register · GIT-01–05, GIT-11–14](../../SOURCES.md)

<div style="break-before: page"></div>

## 2. Inspect before you commit

**1. Start a private lab.** Use one fresh POSIX shell from the course root, without Git overrides. Run each block once. Stop on unexpected errors.

```sh
export GIT_ALLOW_PROTOCOL=file GIT_PAGER=cat
lab=$(sh modules/05-git-collaboration/setup.sh)
printf '%s\n' "$lab"
cd "${lab:?}/ani"
git remote get-url --push origin
git -C "$lab/aram" remote get-url --push origin
git status --short --branch
git log -1 --format='%an <%ae> %s'
cat task.csv
python3 -B -m unittest discover -s tests
```

[Setup script](setup.sh)-ը `git init --bare -b main` հրամանով ստեղծում է `team.git` ընդհանուր պահոցը։ **Bare repository**-ում աշխատանքային պատճեն չկա։ Անիի պանակում ստեղծվում է առաջին գրանցումը։ **Push**-ն ուղարկում է գրանցումները մյուս պահոց և հաջողության դեպքում թարմացնում նշված ճյուղը։ **Clone**-ը պահոցի նոր պատճեն է։ Արամի պատճենն ստացվում է առաջին push-ից հետո։ Երկուսի մոտ էլ `origin`-ը ընդհանուր պահոցի տեղային անունն է։

**Check.** Expect `<lab>/team.git`, `main...origin/main`, `Ani <ani@example.invalid>`, the row below and eight tests, `OK`. Push only to the two verified local paths. The script sets each fictional identity with `git config --local`. Անունը նշում է հեղինակին։ Այն մուտքի իրավունք չի տալիս։

```text
1,Calibrate force sensor,Ani,doing
```

`task.csv`-ն [ուսումնական տվյալների](../../projects/assignment-tracker/data/sample_tasks.csv) առաջին առաջադրանքն է՝ առանց վերնագրի։ Դաշտերն են `id`, `title`, `owner`, `status`։ Ծրագիրն աշխատում է SQLite ֆայլով։ Ուստի ծրագրի թեստերից բացի ստուգեք հենց այս տողը։

**2. Stage once, edit twice.** Use `N` for newtons. Introduce `mN` (millinewtons) deliberately in the second edit.

```sh
git switch -c units
printf '%s\n' '1,Calibrate force sensor (N),Ani,doing' > task.csv
git add -- task.csv
printf '%s\n' '1,Calibrate force sensor (mN),Ani,doing' > task.csv
```

**Predict first.** Which unit would a plain commit record now? Check both comparisons.

```sh
git status --short
git diff
git diff --staged
```

**Result.** `MM task.csv` գրառման առաջին `M`-ը ցույց է տալիս, որ ընտրված տարբերակը փոխվել է HEAD-ի համեմատ։ Երկրորդը ցույց է տալիս, որ ֆայլը փոխվել է նաև ընտրությունից հետո։ `git diff`-ում կտեսնեք `N → mN`, իսկ `git diff --staged`-ում՝ միավորի ավելացումը։ Հիմա կգրանցվեր `N`։ [GIT-01–02, GIT-06–09, GIT-14](../../SOURCES.md)

<div style="break-before: page"></div>

## Worked example 1 · Resolve a same-line conflict

**1. Practice unstaging.** Remove the staged edit. Inspect the remaining file before restoring the agreed unit, staging it again and committing.

```sh
git restore --staged -- task.csv
git status --short
cat task.csv
printf '%s\n' '1,Calibrate force sensor (N),Ani,doing' > task.csv
git add -- task.csv
git diff --staged
git commit -m 'Specify force in newtons'
git status --short
```

`--staged`-ով վերականգնվում է միայն index-ի տարբերակը։ Տեսնում եք բացատ, ապա `M`։ Աշխատանքային ֆայլում դեռ `mN` է։ Վերջին `status`-ը դատարկ է, երբ ֆայլը, index-ը և նոր գրանցումը համընկնում են։ Արամի պանակը դեռ չի փոխվել։ [GIT-10](../../SOURCES.md)

**2. Act as Aram.** Check the destination. Expect the same `team.git` path. Simulate an accepted update to `main` in this disposable lab.

```sh
cd "$lab/aram"
git remote get-url --push origin
printf '%s\n' '1,Calibrate force sensor A,Ani,doing' > task.csv
git add -- task.csv
git diff --staged
git commit -m 'Identify sensor A'
git push origin main
```

**3. Return to Ani.** **Fetch**-ը ստանում է նոր գրանցումները։ `origin/main`-ը տեղային հղում է դեպի ընդհանուր `main`-ի վերջին հայտնի վիճակը։ **Merge**-ը միացնում է մյուս ճյուղի փոփոխություններն ընթացիկ ճյուղին։ **Conflict**-ը բախում է։ Այստեղ Git-ը չի կարող ինքնաշխատ որոշել, թե նույն տողի երկու խմբագրումներից ինչ պահել։

**Predict first.** Will `fetch` change Ani’s local `main`? Which two titles will compete during the merge?

```sh
cd "$lab/ani"
git fetch origin
git show main:task.csv
git show origin/main:task.csv
git status --short
```

**Check.** Only `origin/main` includes `A` in these two rows. Continue on `units` with empty short status. Expect the next merge to exit 1.

```sh
git merge --no-edit origin/main || printf 'merge exit = %s\n' "$?"
git status --short
cat task.csv
```

  ```text
  UU task.csv
  <<<<<<< HEAD
  1,Calibrate force sensor (N),Ani,doing
  =======
  1,Calibrate force sensor A,Ani,doing
  >>>>>>> origin/main
  ```

<div style="break-before: page"></div>

## 3. Check the meaning of the resolution

`UU` նշանակում է, որ երկու կողմն էլ փոխել են ֆայլը, և բախումը դեռ լուծված չէ։ Վերևում Անիի տարբերակն է։ Ներքևում Արամինն է։ Index-ում այս պահին կան սկզբնական և երկու խմբագրված տարբերակները։ HEAD-ը մնում է Անիի գրանցման վրա։

**Vague prompt**

```text
Fix this Git conflict. Keep the latest version.
```

**Illustrative flawed AI response**

> Keep the incoming line because Aram pushed last. Stage it and commit.

**Predict first.** Would that suggestion leave any conflict markers? Which fact would be lost?

**Revised prompt**

```text
Review the conflict block above as text only. HEAD is Ani's units branch.
The incoming origin/main identifies sensor A. Keep the force unit N.
Preserve task 1, Ani and doing. Return exactly one CSV row and state one
check that would catch a missing label. Do not edit files or push.
```

**Check.** Արամի տողն ընտրելիս նշիչները կվերանան, բայց կկորչի միավորը։ Մեկ նյուտոնը հազար միլինյուտոն է։ Միավորի միայն անվանումը փոխելը կարող է սխալ մեկնաբանության պատճառ դառնալ։

**4. Check the recovery point.** Continue with this conflict. To practice aborting and retrying first, follow [Recovery drill](../../handbooks/assets/05-evidence.md).

**5. Replace the whole one-row file.** Stage the resolution. Compare the staged row with the agreed text before committing.

```sh
printf '%s\n' '1,Calibrate force sensor A (N),Ani,doing' > task.csv
git add -- task.csv
git diff --staged --check
git diff --staged
git show :task.csv
python3 -B -m unittest discover -s tests
```

`--check`-ը լռում է, երբ նոր նշիչ կամ ստուգվող բացատների սխալ չի գտնում։ `git show :task.csv`-ն ցույց է տալիս ընտրված տողը։ Ստուգեք բոլոր չորս դաշտերը։ Ակնկալեք ութ հաջող թեստ։ [GIT-03, GIT-09, GIT-11–13](../../SOURCES.md)

**6. Commit and share.** Expect two parent IDs, the combined row and empty status. **Parent**-ը անմիջական նախորդ գրանցումն է։ ID-ները կարող են տարբեր լինել։

```sh
git commit -m 'Merge sensor A with its force unit'
git show -s --format='%h parents %p' HEAD
git push origin units
git --git-dir="$lab/team.git" show units:task.csv
git status --short
```

<div style="break-before: page"></div>

## Worked example 2 · Reverse one shared change

**Revert**-ը նոր գրանցմամբ հակադարձում է ընտրված գրանցման ազդեցությունը։ Հին գրանցումը մնում է պատմության մեջ։ Այստեղ հետարկում ենք մեկ նախորդ ունեցող գրանցում։

**1. Stay in Ani’s copy on `units`.** Save both IDs. Add the reviewer after the error.

```sh
good=$(git rev-parse HEAD)
printf '%s\n' '1,Calibrate force sensor A (mN),Ani,doing' > task.csv
git add -- task.csv
git commit -m 'Switch the label to millinewtons'
bad=$(git rev-parse HEAD)
printf '%s\n' 'Reviewer = Aram' > review.txt
git add -- review.txt
git commit -m 'Name the reviewer'
git push origin units
git log -3 --oneline
git show "$bad" -- task.csv
git status --short
```

**Predict first.** Which file would `git revert HEAD` change now? Read the log newest first.

**Vague prompt**

```text
Undo the mistake on my branch.
```

**Illustrative flawed AI response**

> Revert HEAD. The last commit must contain the wrong unit.

**Revised prompt**

```text
Read the supplied git log and patch without making changes. Identify the
single commit changing (N) to (mN). Preserve the later reviewer note and
all shared history. Give the target ID, a reversal command and checks for
both files before and after a push. State what you cannot verify.
```

**Check.** Վերջին գրանցումը ստեղծել է `review.txt` ֆայլը։ Դրա հետարկումը կհեռացնի ստուգողի անունը։ `git show`-ում գտեք հենց `N → mN` փոփոխությունը։ Համոզվեք, որ վերջին `status`-ը դատարկ է։

**2. Reverse the saved commit.** Check the lab remote before updating it.

```sh
git revert --no-edit "$bad"
git show HEAD:task.csv
git show HEAD:review.txt
git --git-dir="$lab/team.git" show units:task.csv
git diff --exit-code "$good" HEAD -- task.csv
git log --oneline --graph --all
```

**Result.** Տեղային գրանցման մեջ կան `A (N)` և `Reviewer = Aram`։ Ընդհանուր ճյուղում դեռ `A (mN)` է։ `task.csv`-ի համեմատության ելքը դատարկ է, ավարտի կոդը՝ 0։ Պատմության մեջ ստուգեք սկզբնական սխալը, ստուգողի անունն ու հետարկումը։ Եթե հետարկման ժամանակ բախում առաջանա, `git revert --abort`-ով չեղարկեք անավարտ գործողությունը և ճշտեք ընտրված ID-ն։ [GIT-04–05](../../SOURCES.md)

<div style="break-before: page"></div>

## 4. Review the exact branch pair

**3. Push the correction and inspect it as Aram.** Do this only in the lab.

```sh
git push origin units
cd "$lab/aram"
git fetch origin
git diff origin/main...origin/units
git log --oneline origin/main..origin/units
git show origin/units:task.csv
git show origin/units:review.txt
```

**Pull request (PR)**-ը փոփոխությունն առաջարկելու և վերանայելու հարցում է։ **Base**-ը փոփոխությունն ընդունող ճյուղն է։ **Compare** կամ **head** ճյուղում առաջարկվող փոփոխությունն է։ Երեք կետով `diff`-ը համեմատում է վերջին ընդհանուր գրանցումն ու առաջարկվող տարբերակը։ Երկու կետով `log`-ը ցույց է տալիս `units`-ի այն գրանցումները, որոնք `main`-ի պատմության մեջ չկան։

**Check.** Expect two changed files and five commits in that log. `task.csv` gains `(N)`. Sensor `A` was already on `main`. The new `review.txt` contains `Reviewer = Aram`. PR բացելիս ստեղծվում է քննարկում։ Այդ պահին `main`-ը չի փոխվում։

## GitHub walkthrough · paper rehearsal only

Use the web-browser instructions in [GH-01–04](../../SOURCES.md). Assume these branches exist in an authorized GitHub repository. Write the selections on paper. This lab has no GitHub remote. Send nothing.

1. **Author.** On the repository page, choose `units` in the branch menu. Identify **Compare & pull request**. Check **base** `main` and **compare** `units`.
2. **Describe.** Draft the title and body below. **Create Pull Request** would open a review. A draft is available for unfinished work.
3. **Reviewer.** Under **Pull requests**, open the proposal and inspect **Files changed**. Check both paths. Under **Review changes**, choose **Comment**, **Approve** or **Request changes**. **Submit review** would send that decision.
4. **Maintainer.** Check required reviews, automated checks and branch rules. A submitted review and a merge are separate actions. A permitted merge would update the shared base. Local copies need to fetch the new state.

```text
Title    Record the force unit for sensor A and name the reviewer
Base     main                         Compare    units
Change   task.csv adds (N). review.txt names Aram.
Checks   Both final files read from origin/units after fetch.
         Eight tracker tests passed at the merge. CSV checked separately.
Risk     The label assumes the calibration record uses newtons.
Review   Confirm N against the lab specification before merging.
```

**Evaluate the AI review.** Give one point each for the right commit, the preserved reviewer, the two final file checks and an explicit limit on what was verified. Require 4/4. The flawed response earns 0/4. If the destination or the evidence differs, stop and inspect it. Never force a push to resolve disagreement.

[Illustrated notes](../../handbooks/assets/05-reading.md) · [Guided 05-G](../../exercises/05-G.md) · [Independent 05-I](../../exercises/05-I.md) · [Quiz 05-Q](../../exercises/05-Q.md) · [One-page summary](summary.md) · [Roadmap](../../ROADMAP.md)
