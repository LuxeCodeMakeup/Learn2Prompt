# What does “shared” mean?

![Shared absolute path and distinct relative files](store-paths.svg)

**Figure 2.** Conceptual paths on one computer. The left side assumes both people can write to the same existing parent directory. The right side assumes different working directories.

Երկու աշխատող ծրագիր կարող են երկուսն էլ ասել «Created task 1»։ Դա ցույց է տալիս տվյալ գրառման համարը։ Այդ հաղորդագրությունից հնարավոր չէ պարզել, թե երկու կանչերն օգտագործել են նույն ֆայլը։ Brief-ի «մեկ ընդհանուր պահոց» պահանջը պետք է կապել հաջորդ մասնակցի դիտարկման հետ։

**Predict.** Ani adds a task from her directory. Aram starts a new process in another directory. Which fact must remain constant for Aram to see Ani’s row?

**Answer.** Երկուսն էլ պետք է բացեն նույն տվյալների ֆայլը։ Այս նախագծում մեկ բացարձակ ուղին թույլ է տալիս այն ընտրել տարբեր աշխատանքային պանակներից։ Այս մոտեցումը հիմնված է մեկ համակարգիչ օգտագործելու պայմանավորվածության վրա։

**Reproduce the project check.** Run from the course root.

```sh
python3 -m unittest discover -s projects/assignment-tracker/solution/tests -k test_two_directories_share_persisted_tasks -v
```

**Expected result** — One named test passes. It adds tasks from two different working directories using the same database path and reads both persisted rows. [Behavior checks](../../projects/assignment-tracker/solution/tests/test_tracker.py)
