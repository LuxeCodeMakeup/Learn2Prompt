# Prompt library

Սկսեք այն հարցից, որի պատասխանը կարող եք ստուգել։ Ընտրեք համապատասխան ձևանմուշը։ Քառակուսի փակագծերի տեղում գրեք ձեր իրական մուտքերը և սահմանափակումները։ Հետո ստուգեք առաջարկը նույն տվյալներով՝ անկախ նրանից, թե որքան վստահ է ձևակերպված պատասխանը։

| Need | Prompt | Keep as evidence |
|---|---|---|
| Predict a result | [Learning](learning.md) | Two lists from separate processes |
| Check a citation | [Research](research.md) | Exact passage and comparison |
| Scope the first version | [Planning](planning.md) | A requirement and its acceptance check |
| Direct a coding agent | [Implementation](implementation.md) | Two diffs and a negative case |
| Isolate a cause | [Debugging](debugging.md) | Reproduction before a patch |
| Challenge a claim | [Review](review.md) | A counterexample linked to a line |
| Hand off to a teammate | [Release](release.md) | Clean setup, output and test counts |

## Evaluate a revision

1. Save both prompt versions and freeze the inputs.
2. Before running either version, write the exact output or a pass rule per case.
3. Record one row per case. Give credit only for observed evidence.
4. Inspect one remaining failure. Add a fresh case before accepting the revision.

Օրինակ՝ անվան մեծատառերն ու փոքրատառերը տարբերակելու կանոնը պահպանելու համար փորձեք նաև `ani` մուտքը։ Եթե մոդելը հայտնում է միայն ճիշտ անվան հաջող արդյունքը, այդ կանոնի պահպանումը դեռ ստուգման կարիք ունի։

[Scored example](../modules/02-prompt-engineering/README.md) · [Source register · AI-03, AI-04](../SOURCES.md) · [Course](../README.md)
