# Check a promise before signing off

**Requirement R5** — An invalid status must leave saved rows intact.

**Predict.** If the CLI prints an error, is that alone sufficient evidence that the stored task was preserved?

**Answer.** Սխալի հաղորդագրությունը հաստատում է միայն, որ ծրագիրը հայտնել է խնդրի մասին։ Տվյալների վիճակը հաստատելու համար պետք է նորից կարդալ պահված տողերը։ Հարմար ստուգումը միաժամանակ դիտում է ավարտի կոդն ու տողերի համեմատության արդյունքը։

**From the course root**, run the Project A check for invalid updates.

```sh
python3 -m unittest discover -s projects/assignment-tracker/solution/tests -k test_invalid_updates_leave_original_task_intact -v
```

**Expected evidence** — One test runs and passes. Inspect the final assertion: the original task is still owned by Aram in `todo`. The test also checks the nonzero exit for the rejected commands.

## Use the source without borrowing its scope

NASA-ի պահանջների ստուգաթերթը հարցնում է՝ հնարավո՞ր է ցույց տալ պահանջի կատարումը փորձով, ցուցադրմամբ, զննմամբ կամ վերլուծությամբ։ Անիի և Արամի համար դրանից վերցնում ենք մեկ հարց․ «Ի՞նչ պիտի տեսնի թիմակիցը, որպեսզի ընդունի այս պահանջը»։ Ընդհանուր ֆայլի ընտրությունը թիմի այս նախագծային որոշումն է։ [NASA Appendix C](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/)
