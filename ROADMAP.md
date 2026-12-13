# Learn2Prompt · Roadmap

[Study order and file guide](TODO.md) · [Progress checklist](PROGRESS.md)

Տևողությունները մոտավոր են։ G տառով նշված է ուղղորդվող վարժությունը, I տառով՝ ինքնուրույն վարժությունը, իսկ Q տառով՝ հարցաշարը։

| Module | Prerequisite | Minutes | Practice | Project milestone | Demonstrable skill |
|---|---|---:|---|---|---|
| [01 — Choosing how to use AI](modules/01-ai-work/README.md) | Basic Git and Python | 60 | [01-G](exercises/01-G.md) · [01-I](exercises/01-I.md) · [01-Q](exercises/01-Q.md) | B · Source verification | Choose access for a task and verify a claim against the original passage. |
| [02 — Prompt engineering](modules/02-prompt-engineering/README.md) | Module 01 | 75 | [02-G](exercises/02-G.md) · [02-I](exercises/02-I.md) · [02-Q](exercises/02-Q.md) | A · Input/output examples | Compare two prompts on fixed cases and identify a remaining failure. |
| [03 — From idea to project brief](modules/03-project-brief/README.md) | Module 02 | 75 | [03-G](exercises/03-G.md) · [03-I](exercises/03-I.md) · [03-Q](exercises/03-Q.md) | A · One-page project brief | Turn a vague request into a testable handoff and release decision. |
| [04 — Working with a coding agent](modules/04-coding-agent/README.md) | Module 03 | 100 | [04-G](exercises/04-G.md) · [04-I](exercises/04-I.md) · [04-Q](exercises/04-Q.md) | A · Scaffold and focused change | Assign files to agents, review the diff and reproduce the failing and passing tests. |
| [05 — Git and GitHub collaboration](modules/05-git-collaboration/README.md) | Module 04 | 100 | [05-G](exercises/05-G.md) · [05-I](exercises/05-I.md) · [05-Q](exercises/05-Q.md) | A · Shared review | Resolve a conflict and reverse one change while retaining a later edit. |
| [06 — Debugging and testing with AI](modules/06-debugging/README.md) | Module 05 | 90 | [06-G](exercises/06-G.md) · [06-I](exercises/06-I.md) · [06-Q](exercises/06-Q.md) | A and B · Regression tests | Show the same assertion failing on a faulty version and passing after the repair. |
| [07 — Data and research workflows](modules/07-data-workflows/README.md) | Module 06 | 110 | [07-G](exercises/07-G.md) · [07-I](exercises/07-I.md) · [07-Q](exercises/07-Q.md) | B · Report and interpretation | Match numeric positions and distinguish uncertainty from missingness and variation. |
| [08 — Finishing and shipping a project](modules/08-shipping/README.md) | Module 07 | 80 | [08-G](exercises/08-G.md) · [08-I](exercises/08-I.md) · [08-Q](exercises/08-Q.md) | A and B · Clean handoff | Reproduce a README and specify access for local and remote users. |
| [09 — Capstone](modules/09-capstone/README.md) | Module 08 | 150 | [09-G](exercises/09-G.md) · [09-I](exercises/09-I.md) · [09-Q](exercises/09-Q.md) | A · Worked submission / B · Independent analysis | Defend a release decision and verify a sensitivity analysis in a fresh copy. |

## Project scope

- [A · Two-person assignment tracker](projects/assignment-tracker/README.md)
- [B · Materials-science analysis](projects/materials-analysis/README.md)

## Finish the course

1. Reproduce the [worked submission](capstone/worked.md).
2. Complete the [independent brief](capstone/independent.md) using the [milestones](capstone/milestones.md).
3. Score the submitted files with the [rubric](capstone/rubric.md). Record evidence for every required condition.

[Complete PDF](handbooks/Learn2Prompt.pdf) · [Prompt library](prompts/README.md) · [Progress checklist](PROGRESS.md)

## Authoring sequence

1. Open the original sources. Record the exact supporting passages and flag unsupported claims.
2. Use the module sequence and project scopes above to select examples.
3. Implement and test both projects before citing their behavior.
4. Follow the [multi-agent workflow](AGENTS.md) for each approved module. Use STE-inspired Eastern Armenian for explanations and definitions. Keep headings, tasks, technical terms, code and prompts in English.
5. Prepare an illustrated PDF handbook for each completed module. Include the full lesson, practice, solutions, annotated figures and source references. Build the final collection from the approved module materials.
6. Share verified modules as the course develops. Record reproducible failures and fixes. Verify the complete course before the final release.
