# Module 08 · Finishing and shipping a project

**Prerequisite** — [Module 07](../07-data-workflows/README.md), Python 3.12 with `sqlite3`, `venv` and `pip`, a POSIX shell, `mktemp` and access to the packages in Project B.  
**Study time** — 80 minutes. Lesson and illustrated notes 35, guided exercise 15, independent exercise 20, quiz 5, summary 5.  
**Prompting skill** — Ask for a handoff that a teammate can repeat. Separate observed results, untested claims and reasons to hold a release.

## Learning objectives

- Choose the dependencies and document a clean setup for each project.
- Verify a report and a saved task in fresh directories.
- Distinguish repository access, application permissions and local file access.
- Decide what to share, what to withhold and how a teammate can recover.

## 1. Decide what you are shipping

Արամը բացում է Անիի ուղարկած լարման գծապատկերը։ Նա ուզում է կրկնել հաշվարկը։ Բավակա՞ն է նկարը։ Արամին պետք են նաև ծրագիրը, մուտքային ֆայլը և գործարկման քայլերը։

**Release**-ը նախագծի այն տարբերակն է, որը տալիս եք ուրիշներին որոշակի աշխատանքի համար։ **Handoff**-ը այդ աշխատանքի փոխանցումն է՝ ֆայլերով, հրահանգներով ու սպասվող արդյունքով։ **Clean setup**-ի ժամանակ թիմակիցը սկսում է նոր պանակից։ Նա չի օգտագործում հեղինակի արդեն տեղադրած լրացուցիչ փաթեթները կամ նախկին փորձի արդյունքը։

**Dependency**-ն այն բաղադրիչն է, որն անհրաժեշտ է ընտրված գործողության համար։ Python-ի հետ տրամադրվող գրադարանները կազմում են **standard library**-ն։

| Edition | What the teammate must do | Setup decision |
|---|---|---|
| [A · Tracker](../../projects/assignment-tracker/README.md) | Read saved tasks in a new process | Check Python 3.9+ with `sqlite3`. Use a writable local folder. |
| [B · Starter](../../projects/materials-analysis/starter/README.md) | Count measured and missing values | Use Python 3.12 and the standard library. |
| [B · Complete](../../projects/materials-analysis/solution/README.md) | Generate a table, chart and interpretation | Use Python 3.12. Install the supplied requirements in a fresh environment. |

**Virtual environment**-ը նախագծի համար առանձնացված Python միջավայր է։ `venv` գործիքը ստեղծում է այն։ `pip` գործիքը տեղադրում է փաթեթները տվյալ միջավայրում։ **Version pin**-ը պահանջվող տարբերակի ճշգրիտ նշումն է։ Օրինակ՝ [requirements.txt](../../projects/materials-analysis/requirements.txt)-ում `matplotlib==3.10.8` տողը սահմանում է գծապատկեր ստեղծող փաթեթի տարբերակը։ Matplotlib-ն էլ ուրիշ փաթեթների կարիք ունի։ Ֆայլում նշված են նաև դրանց տարբերակները։ Գրանցեք փորձված Python-ը և համակարգը։ [Source register · SHIP-01, SHIP-02](../../SOURCES.md)

## Worked example 1 · Can Aram rebuild the chart?

**Predict first.** A new environment reports `No broken requirements found.` Will it produce the PNG before you install anything? Name the decisive check.

**Vague prompt**

```text
Check the project and tell Aram how to run it.
```

**Illustrative flawed AI response**

> The package check passed. Open report/stress.png to see the finished result. The project is ready to share.

Այդ պատկերը կա արդեն [նախագծի պանակում](../../projects/materials-analysis/report/stress.png)։ Այն կարելի է բացել նույնիսկ առանց Python-ի։ Արամին պետք է նոր հաշվետվություն ստանալ։

**Revised prompt**

```text
Use the Project B README and its synthetic CSV. Work in a fresh temporary
copy with Python 3.12. Exclude old reports and environments. Record the
starting folder and the interpreter. Run pip check before installation,
then try the full report. Record the exit code and whether output exists.
Install only from requirements.txt in that environment. Repeat the same
report command and run the solution tests. Check the 2 mm and 4 mm rows.
Write the shortest successful setup for Aram. Label any unrun checks.
Leave the reference files untouched. Do not publish anything.
```

**Verification.** Start at the course root. Use one shell. Run the blocks separately without `set -e`. The first report attempt deliberately skips the installation step in the [Project B README](../../projects/materials-analysis/README.md).

1. **Prepare the copy.** Keep the environment and report outside the course files.

   ```sh
   course=$PWD
   run=$(mktemp -d)
   cd "$course/projects/materials-analysis"
   cp -R data starter solution measurements.py requirements.txt README.md "$run/"
   cd "$run"
   pwd
   python3 --version
   python3 -m venv .venv
   .venv/bin/python -m pip check
   ```

2. **Try the report before installation.** Read the last error line and capture the exit code immediately.

   ```sh
   .venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
   printf 'Exit %s\n' "$?"
   test ! -e my-report && echo "No report"
   ```

   **Observed result** — `pip check` passed. The report exited with 1 and `ModuleNotFoundError: No module named 'matplotlib'`. No `my-report` directory appeared.

   `pip check`-ը ստուգում է արդեն տեղադրված փաթեթների կախվածությունները։ Այն չի կարդում նախագծի բոլոր ծրագրային ֆայլերը։ [draw()](../../projects/materials-analysis/solution/analysis.py) ֆունկցիան Matplotlib-ը ներմուծում է գծապատկերը պատրաստելիս։ Հենց այդ պահին էլ երևաց բացը։ [Source register · SHIP-10](../../SOURCES.md)

3. **Recover and repeat.** Use the same interpreter, input and output path. If installation fails, stop and record the first package error.

   ```sh
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python -m pip check
   .venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
   printf 'Report exit %s\n' "$?"
   .venv/bin/python -m unittest discover -s solution/tests -v
   printf 'Test exit %s\n' "$?"
   ls my-report
   cat my-report/comparison.csv
   ```

   **Observed result** — `6 positions, 5 matched pairs`. Seven tests passed. Both commands returned 0. The new folder contained `comparison.csv`, `stress.png` and `interpretation.md`.

   ```text
   position_mm,before_MPa,after_MPa,delta_MPa
   2.0,132.0,102.0,-30.0
   4.0,115.0,,
   ```

   **Check the two selected rows.** 2 mm դիրքում 102 − 132 = −30 MPa։ 4 mm դիրքում մնացել է 115 MPa սկզբնական արժեքը։ Վերջին երկու վանդակները դատարկ են։ Բացեք նոր պատկերը։ 4 mm դիրքում ստորին մասում պետք է տեսնեք `No pair` նշումը։ Տվյալները սինթետիկ են։

4. **Protect the first result.** Run the report again with `--out my-report`. Expect exit 1 and `output already exists`. Repeat with `--out second-report`. Keep both folders for comparison.

**Evaluate the answer.** Give one point per demonstrated check below. Require all three for a reproducible handoff.

| Check | Evidence required |
|---|---|
| Fresh start | Working folder, Python version and installation command |
| Failure and recovery | Same report command before and after installation, with results |
| New result | Seven passing tests, new files and both selected rows |

**Score** — The illustrative response earns 0/3. The recorded replay earns 3/3. Սա գործարկման ապացույցների գնահատականն է։ Միայն մանրամասն գրված prompt-ը միավոր չի տալիս։

## 2. Write a README a teammate can follow

**README**-ն ծրագրի առաջին ուղեցույցն է։ Նշեք՝ ինչ արդյունք կստանա ընթերցողը, որտեղից սկսի և ում դիմի, եթե քայլերից մեկը չհաջողվի։ Սխալի վերարտադրման փորձը պահեք առանձին։ Առաջին գործարկման հրահանգներում տվեք կարճ, հաջող ճանապարհը։ [Source register · SHIP-07](../../SOURCES.md)

**When a version changes.** Երբ փոխում եք փաթեթի տարբերակը, պահեք նաև նախկինում ստուգված ցանկը։ Նոր ցանկը փորձեք մեկ այլ միջավայրում։ Նորից համեմատեք և՛ աղյուսակի երկու տողերը, և՛ գծապատկերը։ Եթե պատկերը չի ստեղծվում, ստուգեք՝ տեղադրման հրամանն ու վերլուծությունը նո՞ւյն Python-ն են օգտագործել։ Ստորև երկու հրամաններն էլ նշում են `.venv/bin/python` ուղին։

**Review the excerpt.** Ask a teammate to follow the next instructions in a fresh copy. Record the first step that needs a spoken explanation. Add that detail to the README and repeat the step.

### Sample README excerpt · Complete analysis

> Start in `projects/materials-analysis` in a fresh copy. Use Python 3.12 and a POSIX shell. Allow package downloads. Use a new output directory for the synthetic data.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
.venv/bin/python -m unittest discover -s solution/tests -v
```

> Expect six positions, five matched pairs and seven passing tests. Open `my-report/stress.png`. If the folder already exists, choose a new name. For help, give the project maintainer the version, command, exit code and first relevant error. Remove private details.

## Worked example 2 · Who can change a task?

Անին GitHub-ում կարող է ուղարկել կոդի փոփոխություններ։ Արամին պետք է միայն ավարտված նշել իր աշխատանքը։ Նրանցից յուրաքանչյուրին ի՞նչ մուտք է պետք։ Նախ պարզենք՝ այսօրվա tracker-ն ընդհանրապես ինչ տեղեկություն է ստանում հրամանը տվողի մասին։

**Predict first.** Task 1 belongs to Ani. Will the tracker ask who is running `status 1 done`? Will changing `--db` to a new file show the same task?

1. **Inspect the local behavior.** Start in a new shell at the course root. Use only temporary data.

   ```sh
   app=projects/assignment-tracker/solution/tracker.py
   work=$(mktemp -d)
   db="$work/team.sqlite3"
   python3 "$app" --db "$db" add "Check units" --owner Ani
   python3 "$app" --db "$db" status 1 done
   python3 "$app" --db "$work/other.sqlite3" list
   python3 "$app" --db "$db" list
   ```

   **Observed result** — No sign-in prompt. The first list contained just the header. The second included `1 / Ani / done / Check units`.

   [tracker.py](../../projects/assignment-tracker/solution/tracker.py)-ում `status` հրամանն օգտագործում է առաջադրանքի համարը և նոր կարգավիճակը։ `owner`-ը պատասխանատուի անունն է։ Ծրագիրը չի պարզում, թե ով է մուտքագրել հրամանը։ Երկու մասնակիցներն էլ կարող են փոխել գրառումը, եթե ունեն ֆայլում գրելու իրավունք։ Այլ ուղին բացեց նոր դատարկ բազա։

2. **Choose repository access.** Use the smallest role that covers the actual GitHub task.

   | GitHub organization repository | Example responsibility |
   |---|---|
   | Read | Review the code and discuss a change. |
   | Write | Push a fix to an allowed branch. |
   | Admin | Manage repository access and security settings. |

   Սրանք կազմակերպության պահոցի դերերից երեքն են։ Անձնական հաշվին պատկանող փակ պահոցում կա մեկ owner։ Հրավիրված collaborator-ը նաև գրելու իրավունք է ստանում։ Եթե անձին պետք է միայն դիտել կոդը, այդ հրավերը չափազանց լայն իրավունք է տալիս։ Կարելի է կազմակերպության պահոցում տալ Read դեր կամ տրամադրել կիսվելու համար հաստատված պատճենը։ [Source register · SHIP-04, SHIP-08](../../SOURCES.md)

3. **Design online access.** Use these proposed rules for a future service.

   **Authentication**-ը հաստատում է օգտատիրոջ ինքնությունը։ **Authorization**-ը որոշում է՝ տվյալ օգտատերը կարո՞ղ է կատարել տվյալ գործողությունը տվյալ գրառման վրա։ **Server**-ը հարցումներ ընդունող և պատասխանող ծրագիրն է։ Այն յուրաքանչյուր հարցման համար պետք է ստուգի նաև առաջադրանքի թիմը։ Եթե միայն թաքցնեք խմբագրման կոճակը, հարցումը ստացող ծրագիրը դեռ չի իմանա՝ երբ մերժել փոփոխությունը։

   | Proposed application role | View team tasks | Edit team tasks | Manage team roles |
   |---|---|---|---|
   | Viewer | Yes | No | No |
   | Editor | Yes | Yes | No |
   | Administrator | Yes | Yes | Yes |

   **Scope** — Deny access to another team's tasks for all three roles. Deny access without a valid sign-in. Grant no role by default.

   Django-ն վեբ ծրագրեր ստեղծելու գործիքակազմ է։ Նրա `login_required` ստուգումը պահանջում է մուտք գործել։ `permission_required`-ով կարելի է ստուգել նշված իրավունքը։ Առանձին առաջադրանքի պատկանելությունը ստուգելու կանոնը պետք է ծրագրում սահմանել ու փորձարկել։ [Source register · SHIP-05, SHIP-09](../../SOURCES.md)

4. **Choose where data lives.** For a small service, let clients send requests to one application server. Keep SQLite on that server's machine. If many writes must proceed at once, evaluate a client/server database.

   SQLite-ի նույն ֆայլում միաժամանակ կարող է գրել միայն մեկ գործընթաց։ Ցանցով ընդհանուր ֆայլը տարբեր համակարգիչներից անմիջապես բացելիս կարող են խախտվել ֆայլի կողպման կանոնները։ Օգտատերերին սերվերի միջոցով սպասարկելու դեպքում կարելի է փոփոխությունից առաջ ստուգել դիմողի իրավունքը։ [Source register · SHIP-03](../../SOURCES.md)

**Verification plan · Proposed service, unrun.** Sign in as a Viewer. Read a team task, then request a status change. Expect rejection. Read the task again and check that it is unchanged. Repeat as an Editor on that team and expect a saved change. Repeat with another team's task and expect rejection. Record the final state independently as an authorized reviewer.

## 3. Remove secrets from the handoff

**Secret**-ը գաղտնի արժեք է, որով կարելի է օգտվել ծառայությունից։ Երկու տեղային նախագծերն էլ աշխատում են առանց նման արժեքի։ Ենթադրենք՝ հետագայում tracker-ը պետք է ծառայության միջոցով ծանուցումներ ուղարկի։ **Environment variable**-ը անուն ունեցող արժեք է, որը ծրագիրը կարող է ստանալ գործարկման միջավայրից։

**Fictional configuration example · Unused by both projects**

```text
TRACKER_ALERT_TOKEN=EXAMPLE_ONLY_DO_NOT_USE
```

1. Document the variable name, purpose and who grants access. Use a fake example only.
2. Store a real value in the team's protected secret store. Supply it at runtime. Keep it out of code, prompts, logs, screenshots and archives.
3. If a working value was published, stop distribution and notify the responsible maintainer privately. Prioritize revocation with the provider. Replace it where needed, verify the service, review access logs and coordinate cleanup of exposed copies.

Ֆայլը խմբագրելը չի չեղարկում նախկինում պատճենված բանալին։ Հետևաբար պատասխանատուն պետք է ստուգի նաև տրամադրողի մոտ բանալու կարգավիճակը։ [Source register · SHIP-06, SHIP-11](../../SOURCES.md)

## 4. Make a release decision

**Release check**-ը պահանջի կատարումը հաստատող փորձ է։ **Rollback**-ը նախկինում ստուգված տարբերակին վերադառնալն է։ Ծրագրի տարբերակը փոխելուց առաջ առանձին պահպանեք օգտագործվող տվյալները։ Հին ծրագրով աշխատելիս նախ պարզեք՝ այն կարո՞ղ է կարդալ նոր տվյալների պատճենը։

| Step | Evidence to keep | Hold if… |
|---|---|---|
| 1. Identify | Revision or archive name, intended user, supported task | The requester expects an online service from the local CLI. |
| 2. Inspect | Reviewed file list, shareable data and fake settings | The copy includes credentials, a live database or a local environment. |
| 3. Replay | Fresh setup, test counts and a newly read result | An undocumented local step is needed. |
| 4. Hand over | Teammate's result, limitation, contact and recovery step | The teammate cannot reproduce the promised behavior. |

**Decision for these projects** — The supplied files support local review. Keep the online tracker on hold. No web permission tests ran.

**Recovery.** Preserve the failed copy and first error. Send the last verified version if it still meets the agreed scope. Repair the failing step in a separate copy, repeat the same check, then rerun the full README.

### Teammate review prompt

```text
Check the local handoff for Projects A and B from two fresh copies.
Use only the README in each project. Report the folders, interpreter,
each test count, the tracker totals and the generated chart's missing pair.
Flag any step that required guessing. Keep proposed online checks separate.
Return a local release decision and the first recovery action if blocked.
```

**Reference result** — [Clean-run evidence](../../handbooks/assets/08-evidence.md). A passed 4 starter and 8 solution tests. B passed 4 starter and 7 solution tests. Verify both the [new files](../../handbooks/assets/08-reading.md) and the [storage plan](../../handbooks/assets/08-transfer.md).

## Practice

1. [08-G · Repeat the tracker README](../../exercises/08-G.md)
2. [08-I · Plan access for a remote team](../../exercises/08-I.md)
3. [08-Q · Quiz](../../exercises/08-Q.md)

[One-page summary](summary.md) · [Roadmap](../../ROADMAP.md)
