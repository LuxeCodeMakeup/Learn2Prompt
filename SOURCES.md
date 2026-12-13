# Learn2Prompt · Source register

**Status** — Verified passages and one rejected attribution  
**Access date unless specified** — 2026-12-11  
**Passages rechecked** — 2026-12-13 · Source dates below preserve the original access dates.  
**Verification method** — Full source opened · named section inspected · excerpt matched to source text

Յուրաքանչյուր գրառում պատասխանում է մեկ հարցի․ տվյալ հատվածն ի՞նչ պնդում է հիմնավորում։ `Excerpt` դաշտում բնագրից հատված է։ `Supported claim` դաշտում նշված է, թե ինչ կարելի է եզրակացնել այդ հատվածից։ Գործարկումների փաստացի արդյունքները գրանցված են [VERIFICATION.md](VERIFICATION.md) ֆայլում։

| Modules | Review focus | Records |
|---|---|---|
| 01–02 | Source checking, tool access, prompt design and evaluation | AI-01–AI-05, SCI-01, X-01 |
| 03–04 | Observable requirements, repository instructions, CLI changes and local storage | REQ-01, AI-02, AI-05, AI-06, CLI-01–CLI-02, DB-01, TEST-01 |
| 05 | Local Git state, conflict resolution and GitHub pull requests | GIT-01–GIT-14, GH-01–GH-04 |
| 06 | Assertions and input validation | TEST-01–TEST-05, DATA-02–DATA-03 |
| 07 | Scientific evidence, provenance, matching positions and uncertainty | SCI-01–SCI-06, DATA-01–DATA-06, X-01 |
| 08–09 | Clean setup, permissions, secrets and handoff | SHIP-01–SHIP-11, REQ-01, TEST-01, CAP-01–CAP-03 |
| 01–09 | STE-inspired writing | STYLE-01 |

## AI tools and project requirements

### AI-01 · Does ChatGPT tell the truth?

**Modules** — 01, 07  
**Section** — Practical tips for using ChatGPT responsibly  
**Excerpt** — “Always verify quotes, data, technical information or references to external documents.”

**Supported claim** — ChatGPT-ի պատասխանում նշված հղումը բացեք։ Ստուգեք հոդվածի այն հատվածը, որին վերաբերում է պնդումը։ SCI-01 և X-01 գրառումները ցույց են տալիս, թե ինչպես կարող է իրական հղումն ուղեկցել սխալ եզրակացության։

[Open source](https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth)

### AI-02 · Agent approvals & security

**Modules** — 01, 04, 08  
**Section** — Sandbox and approvals · Codex CLI / IDE extension  
**Excerpt** — “Codex can read files, make edits, and run commands in the working directory automatically.”

**Supported claim** — Տեղային Codex-ի նկարագրված Auto կարգավորմամբ agent-ը կարող է կարդալ և խմբագրել ֆայլերը ու գործարկել հրամաններ աշխատանքային պանակում։ Sandbox mode-ը սահմանում է թույլատրելի գործողությունները։ Approval policy-ն սահմանում է, թե երբ է պահանջվում հաստատում։ Cloud միջավայրն ունի իր կարգավորումները։

[Open source](https://learn.chatgpt.com/docs/agent-approvals-security)

### AI-03 · Prompt engineering

**Modules** — 01, 02, 04  
**Section** — Message formatting with Markdown and XML · Few-shot learning  
**Excerpt** — “Provide examples of possible inputs, along with the desired output from the model.”

**Supported claim** — Երբ կարևոր է ելքի ձևաչափը, տվեք մուտքի օրինակ և դրա ակնկալվող ելքը։ Առանձին գրեք առաջադրանքն ու դրա համար անհրաժեշտ տեղեկությունները։ Օրինակի ազդեցությունը ստուգելու եղանակը տրված է AI-04-ում։

[Open source](https://developers.openai.com/api/docs/guides/prompt-engineering)

### AI-04 · Evaluation best practices

**Modules** — 02, 06, 09  
**Section** — Run and compare evals · Example: Q&A over docs  
**Excerpt** — “Run your test cases and compare the results against your target metrics.”

**Supported claim** — Նախապես ընտրեք չափանիշը։ Երկու prompt-ներն էլ ստուգեք նույն մուտքային օրինակներով։ Ներառեք նաև սահմանային դեպք։ Գրանցեք, թե որ պահանջն է կատարվել յուրաքանչյուր դեպքում։

[Open source](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

### AI-05 · Custom instructions with AGENTS.md

**Modules** — 03, 04  
**Section** — How Codex discovers guidance  
**Excerpt** — “Files closer to your current directory override earlier guidance because they appear later in the combined prompt.”

**Supported claim** — Codex-ը նախագծի արմատից մինչև ընթացիկ պանակը կարդում է կիրառելի հրահանգները։ Եթե երկու հրահանգ հակասում են իրար, ընթացիկ պանակին ավելի մոտ գտնվող ֆայլի հրահանգն ունի առաջնություն։

[Open source](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

### AI-06 · Subagents

**Modules** — 04  
**Access date** — 2026-12-13  
**Section** — Why subagent workflows help  
**Excerpt** — “Be more careful with parallel write-heavy workflows, because agents editing code at once can create conflicts and increase coordination overhead.”

**Supported claim** — Եթե երկու agent միաժամանակ խմբագրում են նույն կոդը, նրանց փոփոխությունները կարող են հակասել իրար։ Learn2Prompt-ում յուրաքանչյուր ֆայլի համար ընտրեցինք մեկ խմբագրող։ Համակարգողը վերջում ստուգում է միավորված արդյունքը։

[Open source](https://learn.chatgpt.com/docs/agent-configuration/subagents)

### CLI-01 · argparse — Parser for command-line options, arguments and subcommands

**Modules** — 04  
**Access date** — 2026-12-13  
**Section** — Python 3.12 · choices  
**Excerpt** — “inclusion in the choices sequence is checked after any type conversions have been performed”

**Supported claim** — Երբ կարգավիճակի համար նշում ենք `type=str.lower`, argparse-ը նախ փոքրատառերի է վերածում մուտքը։ Հետո ստուգում է՝ ստացված արժեքը ներառվա՞ծ է `choices`-ում։

[Open source](https://docs.python.org/3.12/library/argparse.html#choices)

### CLI-02 · Invoking diff (Comparing and Merging Files)

**Modules** — 04, 09  
**Access date** — 2026-12-13  
**Section** — GNU Diffutils · 13 Invoking diff  
**Excerpt** — “An exit status of 0 means no differences were found, 1 means some differences were found, and 2 means trouble.”

**Supported claim** — GNU diff-ի 1 ավարտի կոդը ցույց է տալիս, որ համեմատվող ֆայլերը տարբեր են։ 2 կոդի դեպքում ստուգեք սխալի հաղորդագրությունը։

[Open source](https://www.gnu.org/software/diffutils/manual/html_node/Invoking-diff.html)

### REQ-01 · Appendix C: How to Write a Good Requirement

**Modules** — 03, 04, 09  
**Section** — Verifiability/Testability  
**Excerpt** — “Can the system be tested, demonstrated, inspected, or analyzed to show that it satisfies requirements?”

**Supported claim** — «Հեշտ է օգտագործել» պահանջի համար որոշեք՝ ով ինչ գործողություն պետք է կատարի։ Նշեք՝ ինչ արդյունք պիտի տեսնի ստուգողը։ Թիմն ինքն է ընտրում իր նախագծին համապատասխան չափանիշը։

[Open source](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/)

### DB-01 · sqlite3 — DB-API 2.0 interface for SQLite databases

**Modules** — 03, 04, 08  
**Section** — Tutorial · opening the database connection  
**Excerpt** — “the database tutorial.db in the current working directory, implicitly creating it if it does not exist”

**Supported claim** — Օրինակում sqlite3.connect() ֆունկցիան բացում է սկավառակի ֆայլը։ Հարաբերական անունն այստեղ մեկնաբանվում է ընթացիկ պանակից։ Երկու մասնակիցների համար ընդհանուր տվյալներ նախատեսելիս հստակեցրեք, թե որ ֆայլն են երկուսն էլ բացելու։

[Open source](https://docs.python.org/3/library/sqlite3.html)

## Git and GitHub collaboration

### GIT-01 · Pro Git · What is Git?

**Modules** — 04, 05  
**Section** — The Three States  
**Excerpt** — “Staged means that you have marked a modified file in its current version to go into your next commit snapshot.” · “Committed means that the data is safely stored in your local database.”

**Supported claim** — Working tree-ում խմբագրում եք ֆայլը։ Staging area-ում ընտրում եք հաջորդ commit-ում ներառվող տարբերակը։ Սովորական commit-ը գրանցվում է տեղային պատմության մեջ։ Հեռավար ճյուղի թարմացումը նկարագրված է GIT-04-ում։

[Open source](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F)

### GIT-02 · Pro Git · Recording Changes to the Repository

**Modules** — 04, 05  
**Section** — Viewing Your Staged and Unstaged Changes  
**Excerpt** — “That command compares what is in your working directory with what is in your staging area.” · “This command compares your staged changes to your last commit:”

**Supported claim** — Առաջին հատվածը վերաբերում է git diff-ին։ Այն ցույց է տալիս հետևվող ֆայլերի դեռ չընտրված փոփոխությունները։ Երկրորդը վերաբերում է git diff --staged-ին։ Դրանով ստուգում եք հաջորդ commit-ի համար ընտրված փոփոխությունները։

[Open source](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

### GIT-03 · Pro Git · Basic Branching and Merging

**Modules** — 05  
**Section** — Basic Branching · Basic Merge Conflicts  
**Excerpt** — “To create a new branch and switch to it at the same time” · “run git add on each file to mark it as resolved.”

**Supported claim** — git checkout -b հրամանը ստեղծում է տեղային ճյուղ և անցնում է դրան։ Գրքի օրինակում երկու ճյուղերը տարբեր կերպ են փոխում նույն հատվածը։ Բախումը լուծելուց հետո git add-ով ընտրում եք համաձայնեցված տարբերակը։ Այնուհետև git commit-ով ավարտում եք միաձուլումը։

[Open source](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

### GIT-04 · git-push

**Modules** — 05  
**Section** — DESCRIPTION  
**Excerpt** — “The simplest way to push is git push <remote> <branch>.”

**Supported claim** — Սովորական push-ը տեղային ճյուղի տվյալներն ուղարկում է նշված հեռավար պահոց և հաջողության դեպքում թարմացնում համապատասխան հեռավար ճյուղը։

[Open source](https://git-scm.com/docs/git-push)

### GIT-05 · git-revert

**Modules** — 05  
**Section** — DESCRIPTION  
**Excerpt** — “git revert is used to record some new commits to reverse the effect of some earlier commits”

**Supported claim** — Սովորական git revert-ը նոր commit-ով հակադարձում է ընտրված փոփոխությունը։ Նախորդ commit-ը մնում է պատմության մեջ։ Հղված նկարագրությունը վերաբերում է մաքուր working tree-ից սկսվող գործողությանը։

[Open source](https://git-scm.com/docs/git-revert)

### GH-01 · Creating a pull request

**Modules** — 05  
**Section** — Creating the pull request · web browser  
**Excerpt** — “Use the base branch dropdown menu to select the branch where you want to merge your changes.” · “To create a pull request that is ready for review, click Create Pull Request.”

**Supported claim** — GitHub-ում base branch-ը փոփոխությունն ընդունող ճյուղն է։ Compare branch-ը պարունակում է առաջարկվող փոփոխությունը։ Ստուգեք երկու ճյուղերը, ապա գրեք վերնագիրն ու նկարագրությունը և բացեք pull request-ը։

[Open source](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request)

## Testing and data workflows

### TEST-01 · unittest — Unit testing framework

**Modules** — 04, 06, 09  
**Section** — Test cases · TestCase assertion table  
**Excerpt** — “assertEqual(a, b) a == b” · “assertTrue(x) bool(x) is True”

**Supported claim** — Ոչ դատարկ տողը կարող է անցնել assertTrue ստուգումը, նույնիսկ եթե կարգավիճակը սխալ է։ Եթե պահանջը կոնկրետ արժեք է սահմանում, assertEqual-ով համեմատեք իրական և ակնկալվող արժեքները։

[Open source](https://docs.python.org/3/library/unittest.html)

### DATA-01 · PROV-Overview: An Overview of the PROV Family of Documents

**Modules** — 01, 07, 09  
**Section** — 1. Introduction  
**Excerpt** — “Provenance is information about entities, activities, and people involved in producing a piece of data or thing”

**Supported claim** — Provenance-ը տվյալների ծագման և մշակման պատմությունն է։ Սինթետիկ տվյալների համար գրանցեք՝ ով է կազմել թվերը, ինչ եղանակով և ինչ նպատակով։

[Open source](https://www.w3.org/TR/prov-overview/)

### DATA-02 · csv — CSV file reading and writing

**Modules** — 06, 07  
**Section** — Module Contents · csv.DictReader  
**Excerpt** — “If a non-blank row has fewer fields than fieldnames, the missing values are filled-in with the value of restval (which defaults to None).”

**Supported claim** — DictReader-ը կարճ տողը կարող է կարդալ՝ բացակայող դաշտին տալով None արժեքը։ Ստուգեք տողի կառուցվածքը մինչև թվային հաշվարկը։ Սխալ կառուցվածքով տողը և ճիշտ կառուցվածքով տողի մեջ գիտակցաբար բաց թողած չափումը տարբեր դեպքեր են։

[Open source](https://docs.python.org/3/library/csv.html)

### DATA-03 · pandas.merge

**Modules** — 06, 07  
**Section** — Parameters · how, indicator, validate  
**Excerpt** — “outer: use union of keys from both frames” · ““one_to_one” or “1:1”: check if merge keys are unique in both left and right datasets.”

**Supported claim** — Դիրքը վերցրեք որպես համադրման բանալի։ Երկու կողմի բոլոր դիրքերը պահպանելու համար pandas-ում կա outer միավորում։ indicator-ը ցույց է տալիս, թե որ կողմում կա տվյալ դիրքը։ validate="one_to_one"-ը ստուգում է բանալիների եզակիությունը։ Դատարկ չափման արժեքը պետք է ստուգել առանձին։

[Open source](https://pandas.pydata.org/docs/reference/api/pandas.merge.html)

### DATA-04 · matplotlib.axes.Axes.errorbar

**Modules** — 07  
**Section** — Parameters · x, y, xerr, yerr  
**Excerpt** — “x, y define the data locations, xerr, yerr define the errorbar sizes.” · “All values must be >= 0.”

**Supported claim** — Եթե ուղղահայաց հատվածը ներկայացնում է չափման անորոշությունը, yerr-ին փոխանցեք անորոշության մեծությունը՝ y առանցքի միավորով։ Պատկերի բացատրագրում նշեք, թե ինչ է ներկայացնում հատվածը։

[Open source](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.errorbar.html)

## Scientific evidence and citation check

### SCI-01 · Microstructural and Residual Stress Homogenization of Titanium Sputtering Targets for OLED 6G Applications Through Controlled Rolling and Heat Treatment

**Modules** — 01, 07  
**Section** — 3. Results and Discussion · Figure 2(c) · DOI 10.3390/ma18214965  
**Excerpt** — “Residual stress comparison between the center and edge of the plate annealed at 600 °C for 1 h revealed a large difference of 198.2 MPa”

**Supported claim** — Հեղինակները համեմատել են 3N Ti թիթեղի կենտրոնի և եզրի մնացորդային լարումները՝ 600 °C-ում մեկ ժամ ջերմամշակումից հետո։ Նրանց հաղորդած 198.2 MPa-ն երկու դիրքերի լարումների տարբերությունն է։

[Open source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/)

### X-01 · Rejected attribution

**Modules** — 01, 07  
**Status** — Unsupported by the cited passage  
**Illustrative claim** — “Annealing the plate at 600 °C for one hour reduced its residual stress by 198.2 MPa.”  
**Citation checked** — SCI-01 · Figure 2(c) and accompanying text

Սխալը համեմատության մեջ է։ Պնդումը համեմատում է երկու պահ՝ ջերմամշակումից առաջ և հետո։ Նկարը համեմատում է երկու դիրք՝ կենտրոնն ու եզրը, ջերմամշակումից հետո։ Ժամանակային փոփոխությունը հաշվելու համար անհրաժեշտ են նույն դիրքի սկզբնական և վերջնական արժեքները։

[Open original figure and discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12608695/)

### SCI-02 · Experimental data on the generation of compressive residual stresses via shot peening and subsequent heat treatment in SAE 5160 and DIN 51CrV4 spring steels

**Modules** — 01, 07, 09  
**Section** — Specifications Table · Data collection · DOI 10.1016/j.dib.2025.112415  
**Excerpt** — “with measurements taken every 0.05 mm up to a depth of 0.50 mm.”

**Supported claim** — Այս փորձի ժամանակ հեղինակները SAE 5160 և DIN 51CrV4 պողպատների մնացորդային լարումը չափել են տարբեր խորություններում՝ ռենտգենյան դիֆրակցիայով։ Տվյալների աղյուսակում առանձին են նշված չափման խորությունը և մեթոդի անորոշությունը։ Project B-ի համար նախատեսված թվերը սինթետիկ են։

[Open source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12830134/)

### SCI-03 · International Vocabulary of Metrology (VIM) · Measurement uncertainty

**Modules** — 07  
**Section** — 2.26 · definition and notes 2–4  
**Excerpt** — “non-negative parameter characterizing the dispersion of the quantity values being attributed to a measurand, based on the information used”

**Supported claim** — Measurement uncertainty-ն նկարագրում է այն արժեքների ցրվածությունը, որոնք ունեցած տեղեկության հիման վրա վերագրվում են չափվող մեծությանը։ Տարբեր դիրքերում լարումների տարբերությունը բնութագրում է տարածական փոփոխությունը։ Բացակայող չափման դեպքում այդ դիրքի համար չափված արժեք չունենք։

[Open source](https://jcgm.bipm.org/vim/en/2.26.html)

## Shipping, permissions and handoff

### SHIP-01 · venv — Creation of virtual environments

**Modules** — 07, 08, 09  
**Section** — Opening description · Creating virtual environments  
**Excerpt** — “by default is isolated from the packages in the base environment”

**Supported claim** — Նոր virtual environment-ը սովորաբար մեկուսացնում է նախագծի Python փաթեթները հիմնական միջավայրի փաթեթներից։ Սա օգնում է նկատել այն կախվածությունը, որը մշակողի համակարգում արդեն տեղադրված էր։

[Open source](https://docs.python.org/3/library/venv.html)

### SHIP-02 · Repeatable Installs

**Modules** — 07, 08, 09  
**Section** — Pinning the package versions  
**Excerpt** — “Pinning refers to using the == operator to require the package to be a specific version.”

**Supported claim** — Կախվածության տարբերակը ամրագրելու համար requirements ֆայլում կարելի է օգտագործել ==։ Կրկնելի տեղադրման համար հաշվի առեք նաև մյուս փաթեթների միջոցով տեղադրվող կախվածությունները։

[Open source](https://pip.pypa.io/en/stable/topics/repeatable-installs/)

### SHIP-03 · Appropriate Uses For SQLite

**Modules** — 04, 08  
**Section** — Server-side database · Situations Where A Client/Server RDBMS May Work Better  
**Excerpt** — “clients send requests to the server and get back replies over the network.”

**Supported claim** — Հեռավար տարբերակում հնարավոր է SQLite ֆայլը պահել սերվերի մոտ։ Օգտատերերի ծրագրերը հարցում են ուղարկում ծառայությանը։ Նույն ֆայլը ցանցային պանակում անմիջապես բացելը այլ ճարտարապետություն է. փաստաթուղթը նշում է ֆայլի կողպման հնարավոր խնդիրները։

[Open source](https://sqlite.org/whentouse.html)

### SHIP-04 · Repository roles for an organization

**Modules** — 05, 08  
**Section** — Repository roles for organizations  
**Excerpt** — “Read: Recommended for non-code contributors who want to view or discuss your project” · “Write: Recommended for contributors who actively push to your project”

**Supported claim** — Կազմակերպությանը պատկանող GitHub պահոցում Read դերը հարմար է դիտելու, Write-ը՝ փոփոխություններ ուղարկելու, Admin-ը՝ պահոցը կառավարելու համար։ Այս դերերի կիրառման տիրույթը պահոցն է։ Tracker-ի ներսում առաջադրանք խմբագրելու իրավունքը սահմանում է հենց ծրագիրը։

[Open source](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization)

### SHIP-05 · Using the Django authentication system

**Modules** — 08  
**Section** — The login_required decorator · The permission_required decorator  
**Excerpt** — “If the user is logged in, execute the view normally.” · “@permission_required("polls.add_choice")”

**Supported claim** — Django-ի օրինակում առանձին ստուգվում է՝ օգտատերը մուտք գործե՞լ է և ունի՞ տվյալ գործողության իրավունքը։ Սա առցանց ծրագրի երկու տարբեր ստուգումների օրինակ է։

[Open source](https://docs.djangoproject.com/en/5.2/topics/auth/default/)

### SHIP-06 · Remediating a leaked secret in your repository

**Modules** — 08  
**Section** — Step 4. Revoke the secret  
**Excerpt** — “The most important remediation step is revoking the secret with the secret's provider.”

**Supported claim** — Եթե գործող գաղտնի բանալին հայտնվել է պահոցում, այն չեղարկեք տրամադրողի մոտ։ Միայն ֆայլից հեռացնելու դեպքում նախկինում պատճենված բանալին շարունակում է գործել։

[Open source](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret)

### SHIP-07 · About the repository README file

**Modules** — 04, 08, 09  
**Section** — About READMEs  
**Excerpt** — “How users can get started with the project” · “Where users can get help with your project”

**Supported claim** — README-ում նկարագրեք առաջին գործարկումը և նշեք՝ որտեղ դիմել օգնության համար։ Թիմակցին փոխանցելուց առաջ մաքուր միջավայրում գործարկումն առանձին փորձարկեք։

[Open source](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

## Writing reference

### STYLE-01 · ASD-STE100 Simplified Technical English

**Modules** — 01–09  
**Section** — Official STEMG home page · Issue 9  
**Excerpt** — “a controlled natural language and an international standard to write technical documentation.”

**Supported claim** — ASD-STE100-ը տեխնիկական անգլերենի ստանդարտ է։ Դասընթացի հայերեն բացատրությունների համար օգտագործում ենք STE-inspired բնորոշումը։ Սա նկարագրում է գրելու մոտեցումը։ Հայերեն տեքստի համապատասխանության պաշտոնական գնահատում չի կատարվել։

[Open source](https://www.asd-ste100.org/)

## Verification boundaries

- **Verified** — Վերևում նշված աղբյուրներն ու համապատասխան հատվածները հասանելի էին ստուգման օրը։ SCI-01 և SCI-02 գրառումները հիմնված են հեղինակների ամբողջական հոդվածների վրա։
- **Unsupported** — X-01-ում նշված պնդումը չի բխում վկայակոչված նկարից։
- **Pending project evidence** — Արտաքին աղբյուրը չի կարող հաստատել, որ մեր ծրագրի թեստն անցել է, աղյուսակը ճիշտ է համադրվել կամ թիմակիցը կարող է կրկնել գործարկումը։ Այդ արդյունքները կգրանցվեն նախագծերի փորձարկումից հետո։


## Module 05 · Local collaboration and pull requests

### GIT-06 · git-init

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — OPTIONS · --bare, --initial-branch  
**Excerpt** — “Create a bare repository.” · “Use <branch-name> for the initial branch in the newly created repository.”

**Supported claim** — `git init --bare -b main` հրամանով ստեղծում ենք ընդհանուր պահոց։ Սկզբնական ճյուղի անունը հստակ նշում ենք, որ այն կախված չլինի համակարգչի կարգավորումներից։

[Open source](https://git-scm.com/docs/git-init)

### GIT-07 · git-clone

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — DESCRIPTION · OPTIONS · --bare  
**Excerpt** — “Clones a repository into a newly created directory” · “there is nowhere to check out the working tree.”

**Supported claim** — Սովորական clone-ը նոր պանակում ստեղծում է պահոցի պատճեն։ Bare պահոցում աշխատելու համար բացված ֆայլեր չկան։ Դասի երկու մասնակիցները ֆայլերը փոխում են իրենց առանձին պատճեններում։

[Open source](https://git-scm.com/docs/git-clone)

### GIT-08 · git-config

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — OPTIONS · --local · CONFIGURATION FILE · Variables · user.name, user.email  
**Excerpt** — “For writing options: write to the repository .git/config file.” · “The user.name and user.email variables determine what ends up in the author and committer fields of commit objects.”

**Supported claim** — `--local` ընտրանքով անունն ու էլեկտրոնային հասցեն սահմանում ենք միայն տվյալ պահոցի համար։ Դրանք օգտագործվում են commit-ի հեղինակին ու գրանցողին նշելու համար։ Միջավայրի փոփոխականները կարող են փոխել այդ տվյալները։

[Open source](https://git-scm.com/docs/git-config)

### GIT-09 · git-status

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — Short Format  
**Excerpt** — “X shows the status of the index and Y shows the status of the working tree.” · “unmerged, both modified”

**Supported claim** — Առանց բախման հետևվող ֆայլի առաջին նշանը վերաբերում է index-ին, երկրորդը՝ աշխատանքային տարբերակին։ Չլուծված բախման դեպքում `UU` նշում է, որ երկու կողմն էլ խմբագրել են ֆայլը։

[Open source](https://git-scm.com/docs/git-status)

### GIT-10 · git-restore

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — DESCRIPTION · OPTIONS · --staged  
**Excerpt** — “By default, if --staged is given, the contents are restored from HEAD,” · “Specifying --staged will only restore the index.”

**Supported claim** — Եթե աղբյուրը չենք նշել, `git restore --staged` հրամանը տվյալ ֆայլի համար index-ում վերականգնում է HEAD-ի տարբերակը։ Աշխատանքային ֆայլի խմբագրումը պահպանվում է։

[Open source](https://git-scm.com/docs/git-restore)

### GIT-11 · git-fetch

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — DESCRIPTION · CONFIGURED REMOTE-TRACKING BRANCHES  
**Excerpt** — “Remote-tracking branches are updated” · “the corresponding remote-tracking branches in the refs/remotes/origin/* hierarchy.”

**Supported claim** — Սովորական clone-ից հետո `git fetch origin` հրամանը ստանում է նոր տվյալները և թարմացնում է օրինակ՝ `origin/main` հղումը։ Դրանք ընթացիկ ճյուղին միացնելու համար առանձին քայլ է պետք։

[Open source](https://git-scm.com/docs/git-fetch)

### GIT-12 · git-merge

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — DESCRIPTION · TRUE MERGE  
**Excerpt** — “git merge --abort will abort the merge process and try to reconstruct the pre-merge state.” · “The HEAD pointer stays the same.”

**Supported claim** — Չլուծված բախման պահին HEAD-ը մնում է նույն տեղում։ Միաձուլումը չեղարկելու դեպքում Git-ը փորձում է վերականգնել նախնական վիճակը։ Նախապես չգրանցված փոփոխությունները կարող են խանգարել դրան։

[Open source](https://git-scm.com/docs/git-merge)

### GIT-13 · git-diff

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — OPTIONS · --check  
**Excerpt** — “Warn if changes introduce conflict markers or whitespace errors.”

**Supported claim** — `git diff --staged --check` հրամանը ստուգում է ընտրված փոփոխություններում ավելացած բախման նշիչներն ու բացատների որոշ սխալներ։ Տողի իմաստը պետք է առանձին ստուգել։

[Open source](https://git-scm.com/docs/git-diff)

### GIT-14 · git-switch

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — DESCRIPTION · OPTIONS · -c  
**Excerpt** — “Switch to a specified branch. The working tree and the index are updated to match the branch.” · “Create a new branch named <new-branch> starting at <start-point> before switching to the branch.”

**Supported claim** — Դասում մաքուր աշխատանքային պանակից `git switch -c` հրամանով ստեղծում ենք ճյուղ ու անցնում դրան։ Հաջորդ գրանցումները կավելանան այդ ճյուղին։

[Open source](https://git-scm.com/docs/git-switch)

### GH-02 · Branches

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — Comparing branches in pull requests · Three-dot and two-dot Git diff comparisons  
**Excerpt** — “Pull requests on GitHub show a three-dot diff.”

**Supported claim** — Երեք կետով համեմատելիս ելակետը ճյուղերի վերջին ընդհանուր գրանցումն է։ Վերջնակետն առաջարկվող ճյուղի վերջին գրանցումն է։ Դասում տեղային համեմատությունն անում ենք նույն սկզբունքով։

[Open source](https://docs.github.com/en/pull-requests/reference/branches)

### GH-03 · Reviewing proposed changes in a pull request

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — Submitting your review · web browser  
**Excerpt** — “Above the changed code, click Review changes.” · “Click Submit review.”

**Supported claim** — GitHub-ում Files changed բաժնից կարելի է ուղարկել դիտողություն, հավանություն կամ ուղղման պահանջ։ Ուղղման պահանջի ազդեցությունը միաձուլման վրա կախված է պահոցի կանոններից։

[Open source](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request)

### GH-04 · Merging a pull request

**Modules** — 05  
**Access date** — 2026-12-13  
**Section** — About pull request merges  
**Excerpt** — “Repository rules or branch protection may require reviews, status checks, or an up-to-date branch before merging.”

**Supported claim** — Մինչև միաձուլումը ստուգեք պահոցի կանոնները։ Կարող են պահանջվել վերանայում, հաջող ստուգումներ կամ ճյուղի թարմացում։

[Open source](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request)

## Module 06 · Testing and failure analysis

### TEST-02 · unittest — Command-line options

**Modules** — 06  
**Access date** — 2026-12-13  
**Section** — Python 3.12 · Command-line options · -k  
**Excerpt** — “Only run test methods and classes that match the pattern or substring.”

**Supported claim** — `-k` ընտրանքը սահմանափակում է գործարկվող թեստերի ցանկը։ Եթե սխալ եք գրել անվան մի մասը, հնարավոր է՝ ոչ մի թեստ չգործարկվի։ Ստուգեք գործարկված թեստերի անուններն ու քանակը։

[Open source](https://docs.python.org/3.12/library/unittest.html#command-line-options)

### TEST-03 · Built-in Functions

**Modules** — 06  
**Access date** — 2026-12-13  
**Section** — Python 3.12 · zip  
**Excerpt** — “the i-th tuple contains the i-th element from each of the argument iterables” · “By default, zip() stops when the shortest iterable is exhausted.”

**Supported claim** — `zip()`-ը տարրերը զուգակցում է ըստ հերթականության։ Երկու ցուցակի նույն համարի տարրերը կարող են տարբեր դիրքերի չափումներ լինել։ Եթե ցուցակները տարբեր երկարություն ունեն, լռելյայն կանոնով արդյունքի երկարությունը որոշում է ավելի կարճ ցուցակը։

[Open source](https://docs.python.org/3.12/library/functions.html#zip)

### TEST-04 · SQLite UPDATE

**Modules** — 06  
**Access date** — 2026-12-13  
**Section** — UPDATE · 2. Details  
**Excerpt** — “the UPDATE affects only those rows for which the WHERE clause boolean expression is true.”

**Supported claim** — SQLite-ը թարմացնում է այն տողերը, որոնք բավարարում են `WHERE` պայմանին։ Project A-ում մեկ պատասխանատու կարող է ունենալ մի քանի առաջադրանք։ Ընտրված առաջադրանքը գտնելու համար պայմանում օգտագործեք դրա եզակի `id`-ն։

[Open source](https://www.sqlite.org/lang_update.html)

### TEST-05 · Built-in Types

**Modules** — 06  
**Access date** — 2026-12-13  
**Section** — Python 3.12 · Mapping Types — dict · get · Dictionary view objects  
**Excerpt** — “Return the value for key if key is in the dictionary, else default.” · “Keys and values are iterated over in insertion order.”

**Supported claim** — `after.values()`-ը տրամադրում է արժեքներն այն հերթականությամբ, որով բանալիներն ավելացրել ենք բառարանում։ `after.get(x)`-ը որոնում է հենց `x` բանալին։ Եթե այդ բանալին չկա, այս կանչը վերադարձնում է `None`։

[Open source](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict)

## Module 07 · Matching, units and uncertainty

### SCI-04 · NIST · Combining uncertainty components

**Modules** — 07  
**Access date** — 2026-12-13  
**Section** — Simplified forms · A sum of quantities · Meaning of uncertainty  
**Excerpt** — “if the input estimates xi of the input quantities Xi can be assumed to be uncorrelated, then the second term vanishes.”

**Supported claim** — Եթե երկու արժեքների գնահատականների միջև կորելյացիան ընդունում ենք զրո, տարբերության ստանդարտ անորոշությունը ստանում ենք երկու ստանդարտ անորոշությունների քառակուսիների գումարից քառակուսի արմատ հանելով։ Միայն այդ անորոշությամբ չենք կարող նշել միջակայքի ծածկման հավանականությունը։

[Open source](https://physics.nist.gov/cuu/Uncertainty/combination.html)

### SCI-05 · JCGM 100:2008 · Guide to the expression of uncertainty in measurement

**Modules** — 07  
**Access date** — 2026-12-13  
**Section** — 5.2.1–5.2.4 · Correlated input quantities · Equations (13)–(16)  
**Excerpt** — “There may be significant correlation between two input quantities if the same measuring instrument, physical measurement standard, or reference datum having a significant standard uncertainty is used in their determination.”

**Supported claim** — Տարբերությունը հաշվելիս երկու գործակիցներն են +1 և −1։ Հետևաբար (16) բանաձևում կորելյացիայից կախված անդամը −2r·u₁·u₂ է։ Նույն սարքի օգտագործումը կարող է կապ ստեղծել գնահատականների միջև։ Կապի չափը որոշելու համար լրացուցիչ տեղեկություն է պետք։

[Open source](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf)

### SCI-06 · BIPM · The International System of Units (SI) · Prefixes

**Modules** — 07  
**Access date** — 2026-12-13  
**Section** — Decimal multiples and submultiples of SI units · mega (M) and milli (m)  
**Excerpt** — “Decimal multiples and submultiples of SI units can be written using the SI prefixes listed below”

**Supported claim** — Աղյուսակում M նախածանցին համապատասխանում է 10⁶ բազմապատկիչը, իսկ m նախածանցին՝ 10⁻³։ Ուստի 1 MPa = 1 000 000 Pa, իսկ 1 mm = 0.001 m։ Սյունակի վերնագիրը փոխելիս թվերն ինքնաբերաբար չեն փոխվում։

[Open source](https://www.bipm.org/en/measurement-units/si-prefixes)

### DATA-05 · Python · math.isfinite

**Modules** — 07  
**Access date** — 2026-12-13  
**Section** — Floating point manipulation functions · math.isfinite(x)  
**Excerpt** — “Return True if x is neither an infinity nor a NaN, and False otherwise.”

**Supported claim** — Project B-ի ընթերցիչը տեքստը թվի վերածելուց հետո մերժում է անվերջությունն ու NaN-ը։ Զրոն վերջավոր թիվ է։ Անորոշության նշանը ծրագիրը ստուգում է առանձին։

[Open source](https://docs.python.org/3/library/math.html#math.isfinite)

### DATA-06 · Python · csv.reader

**Modules** — 07  
**Access date** — 2026-12-13  
**Section** — Module Contents · csv.reader  
**Excerpt** — “Each row read from the csv file is returned as a list of strings.”

**Supported claim** — Project B-ում csv.reader-ը տողը բաժանում է տեքստային դաշտերի։ Դաշտերի քանակը, սյունակների անունները և թվային արժեքները ստուգում է նախագծի load ֆունկցիան։

[Open source](https://docs.python.org/3/library/csv.html#csv.reader)

## Module 08 · Release permissions and installation

### SHIP-08 · Permission levels for a personal account repository

**Modules** — 08  
**Access date** — 2026-12-13  
**Section** — Collaborator access for a repository owned by a personal account  
**Excerpt** — “In a private repository, repository owners can only grant write access to collaborators.”

**Supported claim** — Անձնական հաշվին պատկանող փակ GitHub պահոցում collaborator-ը կարող է փոփոխություններ ուղարկել։ Եթե թիմակիցը պետք է միայն կարդա կոդը, այս հրավերը նրան ավելորդ իրավունք կտա։ Կազմակերպության պահոցում կարելի է ընտրել Read դերը։

[Open source](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository)

### SHIP-09 · Customizing authentication in Django

**Modules** — 08  
**Access date** — 2026-12-13  
**Section** — Handling object permissions  
**Excerpt** — “Django’s permission framework has a foundation for object permissions, though there is no implementation for it in the core.”

**Supported claim** — Django-ում առանձին գրառման իրավունքը ստուգելու համար անհրաժեշտ է սահմանել, թե ինչպես որոշել այդ իրավունքը։ Ընդհանուր խմբագրման թույլտվությունից չի հետևում, որ տվյալ օգտատերը կարող է փոխել ուրիշ թիմի առաջադրանքը։

[Open source](https://docs.djangoproject.com/en/5.2/topics/auth/customizing/#handling-object-permissions)

### SHIP-10 · pip check

**Modules** — 08  
**Access date** — 2026-12-13  
**Section** — Description · Examples  
**Excerpt** — “Verify installed packages have compatible dependencies.”

**Supported claim** — pip check-ը ստուգում է տեղադրված փաթեթների հայտարարած կախվածությունների համատեղելիությունը։ Ծրագիրը կարող է պահանջել մի փաթեթ, որը դեռ չի տեղադրվել։ Այդ դեպքը բացահայտելու համար գործարկեք նաև հենց ծրագիրը։

[Open source](https://pip.pypa.io/en/stable/cli/pip_check/)

### SHIP-11 · Remediating a leaked secret in your repository

**Modules** — 08  
**Access date** — 2026-12-13  
**Section** — Step 9. Prevent further leaks  
**Excerpt** — “Use environment variables to store secrets instead of hardcoding them in the codebase.”

**Supported claim** — Եթե ծառայությանը գաղտնի արժեք է պետք, ծրագիրը կարող է այն ստանալ միջավայրի փոփոխականից։ Հրահանգներում ցույց տվեք փոփոխականի անունը և մտացածին օրինակ։ Իրական արժեքը պահեք թիմի համար նախատեսված պաշտպանված տեղում։

[Open source](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret#step-9-prevent-further-leaks)

## Module 09 · Reproducibility and sensitivity

### CAP-01 · Reproducibility and Replicability in Science

**Modules** — 09  
**Access date** — 2026-12-13  
**Section** — National Academies, 2019 · Summary, pp. 7–9 · Recommendation 4-1 and Expected Results from Attempts to Reproduce Research · DOI 10.17226/25303  
**Excerpt** — “That information should include the data, study methods, and computational environment” · “Exact reproducibility does not guarantee the correctness of the computation.”

**Supported claim** — Հաշվարկը կրկնելու համար անհրաժեշտ են տվյալները, մեթոդի նկարագրությունը և գործարկման միջավայրի մասին տեղեկությունը։ Եթե ծրագրում սխալ կա, երկրորդ գործարկումը կարող է տալ նույն սխալ արդյունքը։ Այդ պատճառով մեկ արդյունք առանձին հաշվում ենք ձեռքով։

[Open source](https://www.nationalacademies.org/read/25303/chapter/3)

### CAP-02 · Astropy · jackknife_resampling

**Modules** — 09  
**Access date** — 2026-12-13  
**Section** — Astropy v7.2.0 · astropy/stats/jackknife.py · jackknife_resampling, Returns  
**Excerpt** — “The i-th row is the i-th jackknife sample, i.e., the original sample with the i-th measurement deleted.”

**Supported claim** — Յուրաքանչյուր նոր խմբի համար սկզբնական խմբից հեռացվում է մեկ այլ դիտարկում։ Project B-ում մեկ դիտարկումը նույն դիրքի երկու սինթետիկ արժեքների տարբերությունն է։ Այս վարժության համար համեմատում ենք ստացված խմբերի միջինները։ Դրանցով չափման անորոշություն չենք գնահատում։

[Open source](https://raw.githubusercontent.com/astropy/astropy/v7.2.0/astropy/stats/jackknife.py)

### CAP-03 · statistics — Mathematical statistics functions

**Modules** — 09  
**Access date** — 2026-12-13  
**Section** — Python 3.12 · statistics.mean  
**Excerpt** — “The arithmetic mean is the sum of the data divided by the number of data points.” · “If data is empty, StatisticsError will be raised.”

**Supported claim** — Թվաբանական միջինը հաշվելիս գումարը բաժանում ենք հաշվարկի մեջ մտնող արժեքների քանակի վրա։ Եթե մեկ զույգը հանելուց հետո արժեք չի մնում, միջինն անորոշ է։ Project B-ի լրացուցիչ աղյուսակում այդ վանդակը թողնում ենք դատարկ։

[Open source](https://docs.python.org/3.12/library/statistics.html#statistics.mean)
