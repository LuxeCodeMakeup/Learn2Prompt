# Recovery drill · stop and retry a merge

**Entry point** — Worked Example 1, step 4. Use Ani’s `units` branch with the unresolved conflict. Run this drill only before editing the conflict. If you already finished the example, read the results or repeat the lesson in a fresh lab.

**Predict first.** Which title will return if Ani aborts the merge? Will Aram lose the commit on the shared `main` branch?

## 1. Inspect and abort

```sh
git status --short
git show :1:task.csv
git show :2:task.csv
git show :3:task.csv
git merge --abort
git status --short
cat task.csv
git --git-dir="$lab/team.git" show main:task.csv
```

| Evidence | Title |
|---|---|
| Stage 1 · common ancestor | `Calibrate force sensor` |
| Stage 2 · Ani, HEAD | `Calibrate force sensor (N)` |
| Stage 3 · incoming `origin/main` | `Calibrate force sensor A` |
| Working file after abort | `Calibrate force sensor (N)` |
| Shared `main` after abort | `Calibrate force sensor A` |

**Answer.** Անիի առաջին ստուգումը ցույց է տալիս `UU task.csv`։ Հաջորդ երեք հրամանները կարդում են նույն ֆայլի երեք տարբերակները։ Չեղարկումից հետո երկրորդ `status`-ի ելքը դատարկ է։ Անիի մոտ միավորը պահպանվել է։ Արամի գրանցումը մնացել է ընդհանուր պահոցում։

## 2. Repeat the same merge

```sh
git merge --no-edit origin/main || printf 'merge exit = %s\n' "$?"
git status --short
cat task.csv
```

**Expected** — Exit 1, `UU task.csv`, the same two conflicting titles. Continue at step 5 of Worked Example 1.

**Recovery limit.** Անին միաձուլումը սկսել էր մաքուր աշխատանքային պանակում։ Եթե մինչ այդ ունեիք չգրանցված աշխատանք, Git-ը միշտ չէ, որ կարող է այն վերականգնել։ Նախ ավարտեք կամ առանձին պահպանեք ձեր փոփոխությունները։ Եթե վիճակը սպասվածից տարբեր է, դադարեցրեք փորձը։ Նոր փորձի համար բացեք առանձին պանակ։ [GIT-12](../../SOURCES.md)

[Lesson](../../modules/05-git-collaboration/README.md) · [Guided exercise](../../exercises/05-G.md)
