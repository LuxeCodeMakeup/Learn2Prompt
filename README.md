# Learn2Prompt
A hands-on course in prompt engineering, AI-assisted development, and vibe coding.

**[Start here · File guide and study order](TODO.md)** · [Module 01](modules/01-ai-work/README.md) · [Complete illustrated PDF](handbooks/Learn2Prompt.pdf) · [Roadmap](ROADMAP.md) · [Progress checklist](PROGRESS.md)

9 modules · 19 worked examples · 18 exercises · 9 quizzes with 45 questions · 2 Python projects · 1 worked capstone and 1 independent brief

## Who this course is for

Դասընթացը նախատեսված է ֆիզիկա և տվյալագիտություն ուսումնասիրող ուսանողի համար։ Նախապայմանը Git-ի և Python-ի հիմունքների իմացությունն է։ Նպատակն է գաղափարից հասնել այնպիսի նախագծի, որը թիմակիցը կարող է գործարկել և ստուգել։

## Get the course

**Offline study.** Open the complete PDF or one of the [individual handbooks](handbooks/README.md). The PDF contains the lessons, illustrated notes, prompts, exercises, answer keys and summaries. Use the companion files for the labs.

**GitHub.** Clone the public repository to get the complete course and its Git history.

```sh
git clone https://github.com/LuxeCodeMakeup/Learn2Prompt.git
cd Learn2Prompt
```

**Offline course files.** Extract `Learn2Prompt-Complete.zip` and open the `Learn2Prompt` folder. If you have the Git bundle instead, run these commands in its directory. Use an unused destination folder.

```sh
git clone Learn2Prompt-Complete.bundle Learn2Prompt
cd Learn2Prompt
```

## Setup and study routine

1. Use Python 3.12 with SQLite, `venv` and `pip`. Use Git 2.32+, a POSIX shell, `mktemp`, GNU `diff` and `patch` for the labs. The documented runs use Linux.
2. From the course root, run `python3 tools/check_structure.py`. Keep a personal copy of [PROGRESS.md](PROGRESS.md) as `PROGRESS.local.md`.
3. Start with [Module 01](modules/01-ai-work/README.md). Predict each result before running the command. Use the supplied illustrative responses if you are studying without an AI service.
4. Follow the [Project A README](projects/assignment-tracker/README.md) for the local SQLite tracker. Use the [Project B README](projects/materials-analysis/README.md) to install the pinned chart packages in a separate environment. Online access is needed for package downloads and primary-source checks.
5. After each lesson, complete the guided and independent exercises. Answer the quiz before opening its solution. Save one observed result that could disprove your first prediction.

**Writing style** — STE-inspired Eastern Armenian explanations with English tasks, prompts, code and answers.

## Suggested schedule

Առաջին շաբաթն անցեք 01–02 մոդուլները։ Երկրորդ շաբաթն անցեք 03–04 մոդուլները։ Երրորդ շաբաթը հատկացրեք 05–06 մոդուլներին։ Չորրորդ շաբաթն անցեք 07–08 մոդուլները։ Հինգերորդ շաբաթը հատկացրեք ավարտական աշխատանքին։

**Estimated time** — 14 hours across five weeks, including the capstone. Allow extra time for setup and independent revisions.

## Modules

| Module | Lesson and practice | Illustrated PDF |
|---|---|---|
| 01 | [Choosing how to use AI](modules/01-ai-work/README.md) | [Handbook 01](handbooks/Learn2Prompt-01-ai-work.pdf) |
| 02 | [Prompt engineering](modules/02-prompt-engineering/README.md) | [Handbook 02](handbooks/Learn2Prompt-02-prompt-engineering.pdf) |
| 03 | [From idea to project brief](modules/03-project-brief/README.md) | [Handbook 03](handbooks/Learn2Prompt-03-project-brief.pdf) |
| 04 | [Working with a coding agent](modules/04-coding-agent/README.md) | [Handbook 04](handbooks/Learn2Prompt-04-coding-agent.pdf) |
| 05 | [Git and GitHub collaboration](modules/05-git-collaboration/README.md) | [Handbook 05](handbooks/Learn2Prompt-05-git-collaboration.pdf) |
| 06 | [Debugging and testing with AI](modules/06-debugging/README.md) | [Handbook 06](handbooks/Learn2Prompt-06-debugging.pdf) |
| 07 | [Data and research workflows](modules/07-data-workflows/README.md) | [Handbook 07](handbooks/Learn2Prompt-07-data-workflows.pdf) |
| 08 | [Finishing and shipping a project](modules/08-shipping/README.md) | [Handbook 08](handbooks/Learn2Prompt-08-shipping.pdf) |
| 09 | [Capstone](modules/09-capstone/README.md) | [Handbook 09](handbooks/Learn2Prompt-09-capstone.pdf) |

[One-page project brief](handbooks/03-project-brief-one-page.pdf) · [Handbook index and credits](handbooks/README.md)

## Course files

- [TODO · File guide and study order](TODO.md)
- [Roadmap](ROADMAP.md)
- [Progress checklist](PROGRESS.md)
- [Source register](SOURCES.md)
- [Verification record](VERIFICATION.md) · [Production checkpoints](BUILD_STATUS.md)
- [Multi-agent authoring workflow](AGENTS.md)
- [A · Two-person assignment tracker](projects/assignment-tracker/README.md)
- [B · Materials-science analysis](projects/materials-analysis/README.md)
- [Prompt library](prompts/README.md)
- [Capstone](capstone/README.md)

## License

The [MIT No Attribution license (MIT-0)](LICENSE) covers the original Learn2Prompt code and course materials. These include the lessons, exercises, solutions, prompts, handbooks, original illustrations and synthetic data. You may use, copy, modify, publish, redistribute or sell them without crediting Learn2Prompt.

Third-party material keeps its original terms. In particular, Figure 2 from Kang et al. in Module 01 is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and requires attribution. Keep the [figure credit](handbooks/README.md) when reusing it. See the [source register](SOURCES.md) for quoted excerpts and their origins.
