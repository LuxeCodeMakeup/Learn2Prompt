# Module 02 · One-page prompt guide

| Need | Use | Check |
|---|---|---|
| One field from a supplied row | Short prompt naming the field and output | Compare the returned value with the labeled input. |
| Several deliverables | Goal, relevant context, input, rules, example, outputs and acceptance criteria | Test each deliverable separately. |
| An ambiguous objective | One question distinguishing concrete interpretations | Would the answer change the calculation or action? |
| A prompt revision | Fixed inputs, expected outputs, same scoring rule | Inspect both an improvement and a remaining failure. |

## Copy-ready template

```text
Goal: [decision or action].
Context: [facts that change the answer].
Input: [data or accessible path].
Constraints: [scope, units, missing-data and ambiguity rules].
Example: [small input] -> [expected output].
Deliver: [named outputs and format].
Accept if: [independently checkable conditions].
```

## Evaluation checklist

1. Set the answer key before reading the responses.
2. Keep the answer key separate from the prompt.
3. Use an ordinary case, an ambiguous case and a boundary case.
4. Run both versions on identical inputs. Save the exact responses.
5. Apply one scoring rule. Report the numerator and denominator.
6. Fix the rule behind one failure. Repeat earlier cases and try a new one.

Եթե ճիշտ տվյալից սխալ պատասխան եք ստանում, գտեք այն բառը կամ բաց թողած պայմանը, որը փոխում է ընտրությունը։ Եթե հարցի երկու մեկնաբանություններն էլ ողջամիտ են, խնդրեք ընտրել դրանց միջև։

[Lesson](README.md) · [Guided exercise](../../exercises/02-G.md) · [Independent exercise](../../exercises/02-I.md) · [Quiz](../../exercises/02-Q.md)
