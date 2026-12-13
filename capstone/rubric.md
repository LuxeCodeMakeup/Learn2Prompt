# Project B · Scoring rubric

**Score** — 100 points. Award 5 points for each numbered item supported by the submitted files or a repeatable observation. Award 0 for an absent or incorrect item. Record the file or command beside each award.

| Area | Evidence worth 5 points per item | Maximum |
|---|---|---:|
| Brief | 1. Research question and a prediction. 2. Synthetic origin, units and missing-value rule. | 10 |
| Prompts | 3. Planning prompt with a decision. 4. Focused prompt with allowed files, a preserved behavior and a check tied to the decision. | 10 |
| Baseline | 5. Original inputs and seven passing tests. 6. Six positions, five pairs and correct signed mean. 7. Labeled figure, units and missing 4 mm pair in the report. | 15 |
| Extension | 8. New CLI with a fresh output path. 9. Exact header and ordered omissions. 10. Correct counts and means. 11. Correct empty and single-pair handling. 12. Duplicate and overwrite protection. | 25 |
| Verification | 13. Six automated cases below. 14. Failed zero case with actual and expected rows. 15. Corrective diff and passing rerun. 16. Independent hand calculation for an omission other than 6 mm. | 20 |
| Interpretation | 17. Sign and largest absolute shift with position and units. 18. Synthetic scope and distinction between sensitivity and measurement uncertainty. | 10 |
| Handoff | 19. Complete file list and README with setup, use, tests and recovery. 20. Fresh run with environment, commands, outcomes and release decision. | 10 |
| Total | 20 items | 100 |

## Six required CLI cases

1. **Synthetic plate.** Five ordered omissions, 0, 2, 6, 8 and 10 mm. Four remaining pairs per row. Omitting 6 mm gives −22.00 MPa.
2. **Reordered rows and zero.** Include changes 0 MPa at 2 mm and +4 MPa at 8 mm. Expect 4.00 and 0.00 MPa respectively after omission.
3. **One complete pair.** One output row, zero remaining pairs and a blank mean.
4. **No complete pairs.** Header only.
5. **Duplicate key.** Repeat `2` as `2.0` in the same treatment. Reject the input. Leave no output file.
6. **Existing destination.** Reject the write. Keep the original contents.

## Pass decision

**Pass** — At least 80 points, plus all three conditions below. Otherwise mark **Revise**, identify the first missing observation and repeat that check after the repair.

- Label the data synthetic. Preserve the original input. Limit conclusions to this fixture.
- Reproduce the baseline and the five correct omission rows from a clean folder. Pass all seven original tests and all six new cases.
- Show a real failing check and its passing rerun, one independent computation and the decision linked to each prompt.

Միավորները ցույց են տալիս, թե որ հատվածն է պետք լրացնել։ Օրինակ՝ 90 միավոր ստացած աշխատանքը վերանայման կարիք ունի, եթե ծրագիրը զրոն բացակայող արժեք է համարում։

[Brief](independent.md) · [Milestones](milestones.md) · [Project B](../projects/materials-analysis/README.md) · [Module 09](../modules/09-capstone/README.md)
