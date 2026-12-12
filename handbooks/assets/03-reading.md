# Read the handoff one row at a time

![Task state across the four tracker commands](task-handoff.svg)

**Figure 1.** Project A. Read the top row from left to right. Each box gives the owner and status directly after the command. Task 2 is a separate control row.

**Read the assignment step.** Անիից Արամին անցնելիս փոխվում է միայն պատասխանատուն։ Եթե ծրագիրը նոր ID տա առաջադրանքին, նույն գործը կերևա երկու տարբեր գրառման տեսքով։ Եթե կարգավիճակը վերադառնա սկզբնականին, թիմակիցը կկորցնի սկսված աշխատանքի մասին տեղեկությունը։

**Read the control row.** Երկրորդ գրառումը ցույց է տալիս այն վիճակը, որը պետք է պահպանվի։ Ստուգողը կարող է համեմատել ամբողջ տողը մինչև առաջին առաջադրանքի թարմացումը և դրանից հետո։ Երկու տարբեր վերջնական պատասխանատուներն օգտակար են նաև ընդհանուր հաշվետվությունը ստուգելիս։

| Observation | Requirement it checks | A failure you could detect |
|---|---|---|
| ID stays 1 at reassignment | R2 | Duplicate record created |
| Task 1 remains doing until explicitly completed | R2 | Reassignment reset its status |
| Task 2 still reads Ani / todo | R2 | Update affected another record |
| Team total stays 2 | R4 | Double counting after handoff |

**Transfer.** Եթե թիմակիցը ցանկանում է փոխել առաջադրանքի վերնագիրը, նախ պարզեք՝ աշխատանքային ո՞ր քայլն է դրա կարիքն առաջացրել։ Նոր հրամանն արդեն այլ պահանջ է և պետք է ունենա իր ընդունման ստուգումը։
