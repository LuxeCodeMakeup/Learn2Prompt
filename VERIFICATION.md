# Verification record

## Course scaffold

Run the following command from the Learn2Prompt directory with Python 3.9 or later.

```sh
python3 tools/check_structure.py
```

### Observed output · 2026-12-13

```text
PASS: 9 modules, 18 exercise IDs, 9 quiz IDs and 27 matching answer files.
PASS: project, prompt library and capstone inventory.
PASS: 469 relative file links across 120 Markdown files.
```

The inventory checks confirm file presence and navigation. The learning content and project behavior have separate checks below.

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

## Research

The reviewed register contains 32 verified sources and one rejected attribution. The Module 04 additions cover subagents, Python 3.12 argument conversion and GNU diff exit codes. [Source register](SOURCES.md)

## Deferred checks

| Check | Reason |
|---|---|
| Future lesson content, exercise solutions and quiz reasoning | Modules 05–09 await authoring after Module 04 review. |
| Capstone handoff and final release | These follow completion of the remaining lessons and final verification. |
