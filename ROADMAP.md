# Learn2Prompt · Ուսումնական ուղի

Տևողությունները մոտավոր են։ G տառով նշված է ուղղորդվող վարժությունը, I տառով՝ ինքնուրույն վարժությունը, իսկ Q տառով՝ հարցաշարը։

| Մոդուլ | Նախապայման | Րոպե | Առաջադրանքներ | Նախագծի փուլ | Ստուգելի հմտություն |
|---|---|---:|---|---|---|
| [01 — Choosing how to use AI](modules/01-ai-work/README.md) | Basic Git and Python | 60 | [01-G](exercises/01-G.md) · [01-I](exercises/01-I.md) · [01-Q](exercises/01-Q.md) | B · Source verification | Choose access for a task and verify a claim against the original passage. |
| [02 — Prompt engineering](modules/02-prompt-engineering/README.md) | Module 01 | 75 | [02-G](exercises/02-G.md) · [02-I](exercises/02-I.md) · [02-Q](exercises/02-Q.md) | A · Input/output examples | Compare two prompts on fixed cases and identify a remaining failure. |
| [03 — From idea to project brief](modules/03-project-brief/README.md) | Module 02 | 75 | [03-G](exercises/03-G.md) · [03-I](exercises/03-I.md) · [03-Q](exercises/03-Q.md) | A · One-page project brief | Turn a vague request into a testable handoff and release decision. |
| [04 — Working with a coding agent](modules/04-coding-agent/README.md) | Module 03 | 100 | [04-G](exercises/04-G.md) · [04-I](exercises/04-I.md) · [04-Q](exercises/04-Q.md) | A · Scaffold and focused change | Assign files to agents, review the diff and reproduce the failing and passing tests. |
| [05 — Համագործակցություն Git և GitHub գործիքներով](modules/05-git-collaboration/README.md) | Մոդուլ 04 | 100 | [05-G](exercises/05-G.md) · [05-I](exercises/05-I.md) · [05-Q](exercises/05-Q.md) | A · թիմային վերանայում | Լուծել փոփոխությունների բախումը և ստուգել պատմությունը։ |
| [06 — Սխալների որոնում և թեստավորում](modules/06-debugging/README.md) | Մոդուլ 05 | 90 | [06-G](exercises/06-G.md) · [06-I](exercises/06-I.md) · [06-Q](exercises/06-Q.md) | A և B · սխալի և ուղղման ստուգում | Ցույց տալ, որ նույն թեստը հայտնաբերում է սխալը և հաստատում ուղղումը։ |
| [07 — Տվյալների մշակում և հետազոտություն](modules/07-data-workflows/README.md) | Մոդուլ 06 | 110 | [07-G](exercises/07-G.md) · [07-I](exercises/07-I.md) · [07-Q](exercises/07-Q.md) | B · գծապատկեր և մեկնաբանություն | Համեմատել նույն դիրքի չափումները և բացատրել բացակայող արժեքի ազդեցությունը։ |
| [08 — Նախագծի թողարկում և փոխանցում](modules/08-shipping/README.md) | Մոդուլ 07 | 80 | [08-G](exercises/08-G.md) · [08-I](exercises/08-I.md) · [08-Q](exercises/08-Q.md) | A և B · վերարտադրվող գործարկում | Մաքուր պանակում գործարկել թիմակցի նախագիծը՝ հետևելով README-ին։ |
| [09 — Ավարտական աշխատանք](modules/09-capstone/README.md) | Մոդուլ 08 | 150 | [09-G](exercises/09-G.md) · [09-I](exercises/09-I.md) · [09-Q](exercises/09-Q.md) | A · պատրաստի օրինակ / B · անկախ աշխատանք | Ներկայացնել աշխատող նախագիծը և դրա ստուգման ապացույցները։ |

## Project scope

- [A · Two-person assignment tracker](projects/assignment-tracker/README.md)
- [B · Materials-science analysis](projects/materials-analysis/README.md)

## Authoring sequence

1. Open the original sources. Record the exact supporting passages and flag unsupported claims.
2. Use the module sequence and project scopes above to select examples.
3. Implement and test both projects before citing their behavior.
4. Follow the [multi-agent workflow](AGENTS.md) for each approved module. Use STE-inspired Eastern Armenian for explanations and definitions. Keep headings, tasks, technical terms, code and prompts in English.
5. Prepare an illustrated PDF handbook for each completed module. Include the full lesson, practice, solutions, annotated figures and source references. Build the final collection from the approved module materials.
6. Share verified modules as the course develops. Record reproducible failures and fixes. Verify the complete course before the final release.
