# Illustrated PDF handbooks

[Complete course PDF](Learn2Prompt.pdf) · [Study order and book pages](../TODO.md) · [Course setup](../README.md) · [All seven prompt templates](../prompts/README.md)

| Module | PDF | Companion files |
|---|---|---|
| 01 · Choosing how to use AI | [Download](Learn2Prompt-01-ai-work.pdf) | [Course module](../modules/01-ai-work/README.md) |
| 02 · Prompt engineering | [Download](Learn2Prompt-02-prompt-engineering.pdf) | [Course module](../modules/02-prompt-engineering/README.md) |
| 03 · From idea to project brief | [Download](Learn2Prompt-03-project-brief.pdf) | [Course module](../modules/03-project-brief/README.md) · [One-page brief](03-project-brief-one-page.pdf) |
| 04 · Working with a coding agent | [Download](Learn2Prompt-04-coding-agent.pdf) | [Course module](../modules/04-coding-agent/README.md) · [Scaffold](../modules/04-coding-agent/scaffold/README.md) · [Authoring workflow](../AGENTS.md) |
| 05 · Git and GitHub collaboration | [Download](Learn2Prompt-05-git-collaboration.pdf) | [Course module](../modules/05-git-collaboration/README.md) · [Local lab](../modules/05-git-collaboration/setup.sh) |
| 06 · Debugging and testing with AI | [Download](Learn2Prompt-06-debugging.pdf) | [Course module](../modules/06-debugging/README.md) · [Faulty tracker patch](../projects/assignment-tracker/evidence/owner-wide-update.patch) |
| 07 · Data and research workflows | [Download](Learn2Prompt-07-data-workflows.pdf) | [Course module](../modules/07-data-workflows/README.md) · [Independent audit](../modules/07-data-workflows/audit.py) |
| 08 · Finishing and shipping a project | [Download](Learn2Prompt-08-shipping.pdf) | [Course module](../modules/08-shipping/README.md) · [Handoff checks](assets/08-evidence.md) |
| 09 · Capstone | [Download](Learn2Prompt-09-capstone.pdf) | [Course module](../modules/09-capstone/README.md) · [Capstone files](../capstone/README.md) |

Յուրաքանչյուր PDF-ում սկզբում կարդացեք դասը և փորձեք կանխատեսել օրինակների արդյունքը։ «Illustrated notes» հղումը տանում է պատկերների վերլուծությանը։ Վարժություններից հետո կարող եք բացել ամփոփաթերթն ու լուծումները։ Վերջին բաժնում նշված են աղբյուրները և դասընթացի պանակում օգտագործվող ֆայլերի ուղիները։ Գործնական հրամանները կատարեք դասընթացի տեղային պատճենում։

## Sources and figure credits

- Module 01 reproduces Figure 2 from Kang et al., *Materials* 18 (2025), 4965, unchanged. The paper and the handbook identify the license as CC BY 4.0. [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/) · [Figure](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3697/12608695/d745fd775d49/materials-18-04965-g002.jpg) · [License](https://creativecommons.org/licenses/by/4.0/)
- The stress chart and ranking use the synthetic Project B data. The score matrix visualizes the printed illustrative responses from Module 02. [Project B report](../projects/materials-analysis/report/comparison.csv) · [Source register](../SOURCES.md)

- Module 04 uses two original diagrams of the tracker change and the parallel authoring workflow. [Review loop](assets/04-loop.svg) · [Parallel assignments](assets/04-lanes.svg)

- Modules 05–09 include original diagrams of Git history, task identity, data matching, installation checks and the capstone. All stress plots in Modules 07 and 09 use synthetic teaching data. [Figure source](../modules/07-data-workflows/plot_notes.py) · [Data dictionary](../projects/materials-analysis/data/README.md)

## Rebuild the PDFs

Use Python 3.12, Pandoc 3.1, WeasyPrint 65.1, Matplotlib 3.10.8, the WeasyPrint system libraries and the DejaVu fonts. Run from the course root.

```sh
python3 -m venv .venv-pdf
.venv-pdf/bin/python -m pip install weasyprint==65.1 matplotlib==3.10.8 pypdf==6.21.4
.venv-pdf/bin/python tools/build_handbooks.py
```

Pass a module number to rebuild just that handbook. The builder reads the lesson, exercises, solutions, summary and cited source entries. It also reads the module's illustrated notes in `handbooks/assets/`. Use `--course` to rebuild just the complete edition. The combined PDF includes the [capstone](../capstone/README.md) and [prompt library](../prompts/README.md). Links to executable files point to the file paths listed inside each handbook. Run the commands in the companion download.

## Prepare a module for review

From the course root, run the following command with the environment above.

```sh
.venv-pdf/bin/python -B tools/prepare_review.py 04
```

Use the [authoring workflow](../AGENTS.md) to review the behavior and the rendered pages. To create a course snapshot, add `--archive ../Learn2Prompt-Module-04.zip`. Choose a new filename for each review copy.

## Check the complete release

Run these commands from the course root. The second command checks the existing PDFs and linked sections. It extracts a temporary ZIP and checks the files again. Choose a new archive name if the path already exists.

```sh
python3 tools/check_structure.py
.venv-pdf/bin/python -B tools/prepare_review.py all --archive ../Learn2Prompt-Complete.zip
```
