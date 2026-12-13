# Verification record

## Final inventory

Run the following command from the Learn2Prompt directory with Python 3.9 or later.

```sh
python3 tools/check_structure.py
```

### Observed output · 2026-12-13

```text
PASS: 9 modules, 18 exercise IDs, 9 quiz IDs and 27 matching answer files.
PASS: project, prompt library and capstone inventory.
PASS: 1020 relative file links across 139 Markdown files.
```

The inventory checks confirm file presence, exercise links, prompt sections and navigation. The learning content and project behavior have separate checks below.

## Project A · 2026-12-11

The starter passed four CLI tests. The complete tracker passed eight. All three README walkthroughs ran in a fresh copy. The CSV snapshot matched all three stored tasks. A deliberately faulty update failed the stronger two-row assertion. The corrected implementation passed it. [Commands, environment and results](projects/assignment-tracker/evidence/verification.md)

## Project B · 2026-12-11

Four starter and seven complete-edition tests passed. All three walkthroughs ran from fresh copies. Two clean report runs reproduced the CSV, Armenian interpretation and PNG byte for byte. A faulty row-order comparison failed the independent 2 mm check. The position-based fix passed. [Project B evidence](projects/materials-analysis/evidence/verification.md)

## Module 01 · 2026-12-11

- Executed the lesson and answer-key tracker command from the course root. The single test named `test_status_changes_only_selected_task` passed with exit code 0.
- Executed `python3 -m starter.analysis data/synthetic_stress.csv` from the materials project. The after group had six rows, five readings and one blank. Checked those counts and the 2 mm difference against the raw CSV.
- Opened both original papers and checked the quoted passages. Figure 2(c) in SCI-01 compares two positions. The Specifications Table in SCI-02 reports 0.05 mm intervals up to 0.50 mm depth.
- Checked both worked examples, the two exercise/solution pairs, all five quiz answers and the one-page summary. Prompts and illustrative AI responses are marked separately from actual command results.
- [Module 01](modules/01-ai-work/README.md) · [Practice checklist](PROGRESS.md)

## Module 02 · 2026-12-11

Recomputed the tracker answer key from the Project A snapshot. Checked all 20 per-response scores in the lesson and guided solution. On four cases, the supplied illustrative outputs scored 1/4 and 3/4. On the extended six cases they scored 4/6 and 6/6. These are scores for the printed examples. No live model comparison was run.

Checked the Project B excerpts against the raw CSV. Independently ranked the five complete pairs by initial minus final stress. The maximum decrease was 36 MPa at 0 mm. The lowest observed final stress was 64 MPa at 10 mm. The incomplete 4 mm pair was excluded. Confirmed three worked examples, two exercise/solution pairs, five matched quiz answers and a summary. [Module 02](modules/02-prompt-engineering/README.md)

## Illustrated handbooks · 2026-12-11

Ran `python tools/build_handbooks.py` with Pandoc 3.1.11.1, WeasyPrint 65.1 and Matplotlib 3.10.8. Rendered and inspected all 30 pages. Both PDFs have searchable Armenian text, English prompts and internal navigation. Checked page bounds and resolved 73 internal links. Confirmed 14 external HTTPS link annotations. The real Figure 2 from Kang et al. has a credit, source and CC BY 4.0 license. Project B figures identify their synthetic data. Executed the printed Python scoring example and matched both output lines.

## Module 03 · 2026-12-11

Executed the lesson command blocks from the course root with a fresh SQLite file. At handoff, task 1 was Aram / doing and task 2 was Ani / todo. The final Team counts were 1 todo, 0 doing, 1 done, 2 total. Each of the three targeted commands printed one passing test. The complete tracker suite passed all eight tests. Built the illustrated handbook and standalone one-page brief from the same Markdown brief. [Lesson](modules/03-project-brief/README.md) · [Printable brief](handbooks/03-project-brief-one-page.pdf)

## Module 04 · 2026-12-13

The coordinator assigned the empty-folder scaffold, isolated status change, practice files and illustrations to four separate agents. A fifth agent reviewed the integrated material. The coordinator replayed the commands in clean copies. The reference projects match the previous Module 03 snapshot byte for byte. No timing comparison was performed.

### Behavioral checks

Use Python 3.12.14 and a POSIX shell with `mktemp`, GNU `diff` and `patch`. Start at the course root. The [lesson](modules/04-coding-agent/README.md) gives the commands and paths for each step. The `work` variable refers to a fresh copy for each separate change.

1. **Generated scaffold.** The original five files passed six tests. Reversing the [review patch](modules/04-coding-agent/scaffold-review.patch) in a temporary copy restored the generated files. The original `--db :memory: add Draft --owner Ani` printed `Added task 1` with code 0. The next `list` printed only the header. The empty path gave the same result.
2. **Persistence check.** After adding the new test, `python3 -B -m unittest discover -s modules/04-coding-agent/scaffold/tests -k test_rejects_nonpersistent_database -v` failed three subtests for `:memory:`, an empty string and a spaces-only string. After the parser fix the targeted test passed. The reviewed CLI rejected the memory database with code 2. All seven tests passed. Replayed the scaffold README. The final rows were Ani / doing and Aram / todo.
3. **Focused change.** In a copy of Project A, `python3 -B -m unittest discover -s "$work/tests" -v` passed eight baseline tests. Applied `status-test.patch` with `patch -d "$work" -p0`. Adding `-k test_status_ignores_case` to the test command selected one test. The four mixed-case subtests each encountered CLI exit 2. The test runner exited 1. After `status-fix.patch`, both `diff -u` calls returned 1 as expected. The same targeted command passed, then all nine tests passed.
4. **Scope check.** Replayed the status and invalid owner commands in the [illustrated review](handbooks/assets/04-evidence.md). The original, focused and deliberately overbroad versions returned 2/2, 0/2 and 0/0. The overbroad version passed all nine tests but stored an unwanted second task. Removing the owner conversion restored the expected rejection and left one row.
5. **Practice.** Replayed the offline instructions for 04-G and both solution scripts. The guided list retained task 1 as `todo` and changed only task 2 to `done`. The [04-I solution](solutions/04-I.md) failed on the padded name before the fix. The CLI returned 2 and the runner returned 1. The two diffs showed the new test and one parser line. The targeted test and all nine tests passed in this separate copy. Matched five quiz questions to five answers and explanations.

### Review tools and handbook

Ran the following commands in the handbook environment with WeasyPrint 65.1 and pypdf 6.21.4. Use a fresh destination for the second command.

```sh
python -B tools/prepare_review.py 04
python -B tools/prepare_review.py 04 --archive ../Learn2Prompt-Module-04.zip
```

Rendered and inspected all 17 pages. Confirmed a one-page summary, two diagrams, searchable Armenian and English, in-page text bounds, 51 resolved internal PDF links and eight HTTPS link annotations. Checked the draft and PDF validators on Modules 01–04. In disposable copies, the workflow rejected an unfinished module, mismatched quiz numbering and an archive missing a linked fixture. Four unrelated files stayed out of the archive. The tool refused to overwrite an existing ZIP. The original Module 04 review snapshot contains 161 listed files. Its extracted tree passed the same navigation checks.

## Git distribution checks · 2026-12-13

Exported the staged course with `git checkout-index --all --prefix="$work/review/"` into a fresh temporary directory. Checked the staged filenames against `tools/review-files.txt`. All five PDFs opened. No listed path matched `git check-ignore --no-index --stdin < tools/review-files.txt`. The ignore rules covered personal progress, local databases, Python environments, credentials and generated reports.

Ran `python3 -B -m unittest discover -s tests -v` in the Project A starter, solution and Module 04 scaffold folders. The suites passed 4, 8 and 7 tests. From the Project B root, the starter passed 4 tests. Installed `requirements.txt` in a fresh virtual environment and ran `.venv/bin/python -m pip check`. The complete edition passed 7 tests. Running `.venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report` followed by `diff -qr report my-report` reproduced the three report files exactly. The five suites passed 30 tests in total.

The Git distribution adds a root `.gitignore` and `LICENSE` to the reviewed 161 files. The MIT-0 license text matches the [SPDX text](https://spdx.org/licenses/MIT-0.html) and the [Open Source Initiative text](https://opensource.org/license/mit-0) after normalizing quotes and whitespace and filling in the year and copyright holder. The Module 01 research figure retains its original CC BY 4.0 credit.

## Final course checks · 2026-12-13

### Scope and environment

The starting revision was `0cb3693`. The two reference projects remained byte-identical to that revision. Five agents researched separate topics, checked teaching cases and wrote the remaining modules. A separate review covered Modules 05 and 06. After a workspace reconnection the saved files were recovered, a specialist finished the capstone diagrams and an independent reviewer checked Modules 07–09. The coordinator integrated the files and repeated the critical runs. This is a local self-replay. No external teammate or student trial took place.

The execution environment was Linux, Python 3.12.14, SQLite 3.53.1 and Git 2.56.1. Handbooks used Pandoc 3.1.11.1, WeasyPrint 65.1, Matplotlib 3.10.8 and pypdf 6.21.4. Extra visual checks used PyMuPDF 1.26.6. Commands below start at the course root unless another directory is named. The printed examples use `python` for the activated handbook environment.

### Research and scope of evidence

- Opened the source documents and compared the stated sections, quotations and claims. The register contains 60 positive records and the deliberately unsupported attribution X-01. A final text comparison matched the quoted excerpts of all 60 positive records after normalizing whitespace and quotation marks. A repeat request for the GNU diff manual returned 503. The copy opened earlier in this run supplied the passage for CLI-02.
- Checked Git behavior against Pro Git, command manuals and local observations. Checked the PR screens and roles against the current GitHub documentation. Compared the NIST and JCGM uncertainty rules with the worked calculations. Cross-checked the reproducibility definition, the leave-one-out operation and the arithmetic mean separately.
- The synthetic input supplies neither a material safety claim nor a known correlation. Both remain outside the reported findings. Documentation describes published interfaces. The commands and assertions below provide the evidence for these particular files.
- The lesson authors used labeled illustrative responses and real local command results. No live comparison of models or statistical estimate of prompt performance was made. The Armenian explanations are STE-inspired.

### Fresh project runs

Executed the shell blocks in both project READMEs and both starter and solution READMEs per project, each in a separate working copy. Used a new Python environment for each full Project B setup. These are the suite commands from the two project roots.

```sh
# projects/assignment-tracker
python3 -m unittest discover -s starter/tests -v
python3 -m unittest discover -s solution/tests -v

# projects/materials-analysis
python3 -m unittest discover -s starter/tests -v
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
.venv/bin/python -m unittest discover -s solution/tests -v
diff -qr report my-report
```

| Target | Passed | Decisive observation |
|---|---:|---|
| A starter | 4 | Added tasks persisted across separate CLI calls. |
| A solution | 8 | The team had 1 todo, 1 doing and 1 done. Ani had 1 task and Aram had 2. |
| B starter | 4 | Six after rows include one missing reading. |
| B solution | 7 | Both clean runs matched all three reference files byte for byte. |
| Module 04 scaffold | 7 | Rejected nonpersistent databases. The focused change is a separate exercise. |
| Module 07 audit | 2 | Rejected damaged exports and accepted explicit empty fields. |
| Module 09 extension | 6 | All five omission rows, zero, one or no pairs, duplicate keys and overwrite checks passed. |
| Total | 38 | Distinct test methods in the seven distributed suites. Replays and temporary exercise tests are excluded. |

### Module 05 · Collaboration

Replayed the shell blocks of [the lesson](modules/05-git-collaboration/README.md), [05-G](solutions/05-G.md) and [05-I](solutions/05-I.md) in three independent temporary labs. Each starts with `lab=$(sh modules/05-git-collaboration/setup.sh)` at the course root. Pushes went only to a disposable `team.git`.

1. `git status --short` produced `MM task.csv`. The staged unit was N. The working unit was mN. Unstaging kept the second edit.
2. `git merge --no-edit origin/main` exited 1 with `UU task.csv`. The drill inspected index stages 1–3. Aborting and merging again restored the conflict.
3. `git diff --staged --check` passed on the resolution. The Project A tests passed. The merge had two parents.
4. `git revert --no-edit "$bad"` restored N while keeping the reviewer. A second clone fetched the pushed result. `git diff origin/main...origin/units` showed two paths. The lesson log contained five commits beyond main. The two solutions produced two and three respectively.

### Module 06 · Diagnosis and regression checks

Followed the two project `prompt-trace.md` files with `patch -p0` in temporary copies. Reversed the patches with `patch -R -p0` in the same copies. Ran [the lesson](modules/06-debugging/README.md) and both solution sequences.

| Fault | Observed failure | Passing rerun |
|---|---|---|
| A · owner-wide update | Checking task 2 alone passed. The `-k status_changes_only_selected_task` test saw both IDs done and exited 1. | After repair ID 1 remained todo. The focused test and all eight solution tests passed. |
| B · row-order patch | The `-k test_position_matching` assertion failed with `-20.0 != -30` at 2 mm. Sorting the input could hide the defect. | Looking up the numeric position restored −30 MPa. The focused test and all seven tests passed. |
| 06-G and 06-I | The new checks exercised a second owner and the difference between zero and missing. | The temporary suites passed 9 and 8 tests respectively. |

### Module 07 · Synthetic workflow

Replayed the [lab](modules/07-data-workflows/README.md), [07-G](solutions/07-G.md) and [07-I](solutions/07-I.md) in the same lesson shell. A missing uncertainty, wrong field count, incomplete reading, negative uncertainty, non-finite value and duplicate numeric position each exited 1 without creating the requested report.

```sh
python3 -B modules/07-data-workflows/audit.py projects/materials-analysis/data/synthetic_stress.csv projects/materials-analysis/report/comparison.csv
python3 -B -m unittest discover -s modules/07-data-workflows -v
python modules/07-data-workflows/plot_notes.py "$(mktemp -d)/figures"
```

- Matched the raw signed differences −36, −30, +5, −14 and −8 MPa by position. The 4 mm pair is incomplete. Sum −83 MPa, paired mean −16.60 MPa. Subtracting the two groups' available means gives −18.30 MPa because the denominators differ.
- At 2 mm, two 4 MPa standard uncertainties give √32 ≈ 5.66 MPa for zero correlation. Assuming +0.5 gives 4.00 MPa. The two regenerated teaching figures matched the distributed PNG files byte for byte.
- The second fixture has five positions and three complete pairs. The signed changes are +6, 0 and −11 MPa. The mean is −5 / 3 ≈ −1.67 MPa. Position 5 mm has an explicit blank. At 7 mm no before row exists.
- Independent review found a false pass in the audit helper. With `4.0,115.0` or `4.0,115.0,,,junk` replacing `4.0,115.0,,`, it silently accepted both. The new regression test first returned two failures and a header error. Exact headers and field counts fixed the problem. Both tests passed. Both valid fixtures still passed. Rechecked the 4 mm quiz answer and overlapping zero markers.

### Module 08 · Release and permissions

Executed the [shipping example](modules/08-shipping/README.md) and [stale-file check](handbooks/assets/08-evidence.md). A new environment passed `pip check` before installing Matplotlib. The actual chart run failed with `ModuleNotFoundError` and exit 1. Installing the pinned dependencies made the command and seven solution tests pass. Reusing the output folder exited 1. A fresh folder reproduced the comparison table. The tracker followed the selected SQLite file and did not authenticate an owner. The service access matrix is a design exercise. No online multi-user service was deployed.

### Module 09 · Capstone

1. Ran `python3 -B capstone/check_handoff.py projects/assignment-tracker` and the [worked replay](capstone/worked.md). All seven acceptance checks passed. Invalid status `closed` returned 2 and preserved the rows.
2. Applied `duplicate-title.patch` only in a temporary copy. The original eight tests and team totals still passed. The separate checker failed first at R2. ID 2 changed instead of ID 1. After the reverse patch the checker exited 0, with Aram / 1 / done and Ani / 2 / todo. A fresh copy repeated all seven checks.
3. Replayed the [independent solution](solutions/09-I.md) and the corrected reference README after assembling its inputs. `.venv/bin/python -B -m unittest test_sensitivity -v` passed all six cases. Replacing the explicit missing-value guard with a truth-value check dropped zero. The zero test failed and then passed after restoring the guard.
4. Independently checked the five omission means in order. They were −11.75, −13.25, −22.00, −17.25 and −18.75 MPa. The largest absolute shift was 5.40 MPa at 6 mm. Reversing the sign changed both means and preserved that shift. Two independent setup directories produced identical CSVs. The final clean handoff folder contained exactly the 14 required files and no environment.

### Course, handbooks and distribution

```sh
python3 tools/check_structure.py
python -B tools/build_handbooks.py
python -B tools/prepare_review.py all --archive ../Learn2Prompt-Complete.zip
git diff --check 0cb3693 HEAD
git ls-files | LC_ALL=C sort | diff -u tools/review-files.txt -
git bundle create ../Learn2Prompt-Complete.bundle HEAD main
git bundle verify ../Learn2Prompt-Complete.bundle
work=$(mktemp -d)
git clone ../Learn2Prompt-Complete.bundle "$work/Learn2Prompt"
git -C "$work/Learn2Prompt" fsck --full
python3 "$work/Learn2Prompt/tools/check_structure.py"
```

- Confirmed the inventory, the learner checklist and the roadmap. Counted 19 worked examples, 18 exercises, nine five-question quizzes and 27 matched solution pages. Reviewed all seven prompt categories. The learning example showed one task in the original database and only a header in the second.
- Checked the nine individual PDFs, one-page project brief and complete PDF. Individual handbooks have 15, 15, 15, 17, 19, 17, 19, 18 and 28 pages. Each summary fits one page. A clean clone rebuilt all 11 PDFs. In Modules 01–03 the new builder moved the shared access date to each reference. Those three PDFs were refreshed from the clean build. All delivered PDFs now match that build in page count and extracted text. The complete edition contains 172 pages with 122 named sections checked. Rendered the pages and reviewed the contact sheets, Armenian text, figures, references and navigation. Fixed a stray link page and a split rubric. The complete PDF has 587 internal and 101 HTTPS link annotations. Internal targets resolved and extracted text stayed within the pages. Repeated annotations may point to the same URL.
- Reviewed the explicit manifest against Git, local ignore rules and a scan for credential patterns. The single workspace path is part of the recorded scaffold assignment in Module 04. It includes a substitution instruction. No credential values, database files or environments were found.
- The first ZIP comparison correctly detected an earlier checkpoint file in the rehearsal archive. Regenerating both packages from one revision fixed the mismatch. For the original release at `121fc48`, verified ZIP member checksums, extracted links and all 207 files against the checkout and the bundle clone. The bundle contains complete history for main. The fresh clone passed `git fsck --full`, all 38 tests, the seven tracker acceptance checks and byte comparison of the three regenerated report files. The working tree remained clean.

### Publication and limits

- Authenticated GitHub lookup for `LuxeCodeMakeup/Learn2Prompt` returned 404. The REST creation request returned 403, `Resource not accessible by integration`. The GitHub CLI command `gh repo create LuxeCodeMakeup/Learn2Prompt --public` also returned a GraphQL permission error on `createRepository`. No remote history was changed.
- The initial publication attempt could not push or verify a public clone. The later publication is recorded below. The GitHub PR walkthrough was checked against documentation only. No live PR or review was submitted. The local clone above uses the Git bundle.
- Runs cover the documented Linux environment. Windows, macOS, simultaneous remote writers, live service authorization and results on real materials were outside these checks.


## Study guide update · 2026-12-13

- Added `TODO.md` to the 208-file release. The guide points to all 207 other files. The README, roadmap, progress checklist and handbook index link back to it.
- Rendered the guide with Pandoc in GitHub Flavored Markdown mode. Checked every target and all 19 links to headings. Compared each of the nine book page ranges with the named destinations in the 172-page course PDF. Checked the order of the 27 exercise and quiz links and the prompt appendix on pages 165–172.
- Ran the first-session shell block twice in a fresh copy. Both personal files matched their templates on the first run. A checkmark added to each survived the second run. `git check-ignore -v PROGRESS.local.md TODO.local.md` confirmed both files stay local.
- The release checks above apply to the updated ZIP and bundle. The original course PDFs and project sources are unchanged.

## GitHub publication · 2026-12-13

The owner created the public repository `LuxeCodeMakeup/Learn2Prompt`. GitHub reported write access and `git ls-remote origin` showed no existing references. Pushed the complete local history to `main` with a regular Git push. Verified the public clone with GitHub token variables unset, credential helpers disabled and terminal prompts disabled. The cloned commit matched the local release. `git fsck --full` and `python3 -B tools/check_structure.py` passed. Refreshed the ZIP and Git bundle from the published revision.
