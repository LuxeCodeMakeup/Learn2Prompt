# Illustrated PDF handbooks

| Module | PDF | Companion files |
|---|---|---|
| 01 · Choosing how to use AI | [Download](Learn2Prompt-01-ai-work.pdf) | [Course module](../modules/01-ai-work/README.md) |
| 02 · Prompt engineering | [Download](Learn2Prompt-02-prompt-engineering.pdf) | [Course module](../modules/02-prompt-engineering/README.md) |
| 03 · From idea to project brief | [Download](Learn2Prompt-03-project-brief.pdf) | [Course module](../modules/03-project-brief/README.md) · [One-page brief](03-project-brief-one-page.pdf) |
| 04 · Working with a coding agent | [Download](Learn2Prompt-04-coding-agent.pdf) | [Course module](../modules/04-coding-agent/README.md) · [Scaffold](../modules/04-coding-agent/scaffold/README.md) · [Authoring workflow](../AGENTS.md) |

Յուրաքանչյուր PDF-ում սկզբում կարդացեք դասը և փորձեք կանխատեսել օրինակների արդյունքը։ «Illustrated notes» հղումը տանում է պատկերների վերլուծությանը։ Վարժություններից հետո կարող եք բացել ամփոփաթերթն ու լուծումները։ Վերջին բաժնում նշված են աղբյուրները և դասընթացի պանակում օգտագործվող ֆայլերի ուղիները։ Գործնական հրամանները կատարեք դասընթացի տեղային պատճենում։

## Sources and figure credits

- Module 01 reproduces Figure 2 from Kang et al., *Materials* 18 (2025), 4965, unchanged. The paper and the handbook identify the license as CC BY 4.0. [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/) · [Figure](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3697/12608695/d745fd775d49/materials-18-04965-g002.jpg) · [License](https://creativecommons.org/licenses/by/4.0/)
- The stress chart and ranking use the synthetic Project B data. The score matrix visualizes the printed illustrative responses from Module 02. [Project B report](../projects/materials-analysis/report/comparison.csv) · [Source register](../SOURCES.md)

- Module 04 uses two original diagrams of the tracker change and the parallel authoring workflow. [Review loop](assets/04-loop.svg) · [Parallel assignments](assets/04-lanes.svg)

## Rebuild the PDFs

Use Python 3.12, Pandoc 3.1, WeasyPrint 65.1, Matplotlib 3.10.8, the WeasyPrint system libraries and the DejaVu fonts. Run from the course root.

```sh
python3 -m venv .venv-pdf
.venv-pdf/bin/python -m pip install weasyprint==65.1 matplotlib==3.10.8 pypdf==6.21.4
.venv-pdf/bin/python tools/build_handbooks.py
```

Pass a module number to rebuild just that handbook. The builder reads the lesson, exercises, solutions, summary and cited source entries. It also reads the module's illustrated notes in `handbooks/assets/`. When a new module is complete, register its folder and source IDs in the builder and add its illustrated notes before final course assembly.

## Prepare a module for review

From the course root, run the following command with the environment above.

```sh
.venv-pdf/bin/python -B tools/prepare_review.py 04
```

Use the [authoring workflow](../AGENTS.md) to review the behavior and the rendered pages. To create a course snapshot, add `--archive ../Learn2Prompt-Module-04.zip`. Choose a new filename for each review copy.
