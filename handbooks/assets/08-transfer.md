# Trace a task update on two computers

![Local CLI access and a proposed server that checks each request before changing stored data](08-storage.svg)

**Figure 2.** Project A · Original diagram. A shows the supplied CLI. B shows a proposed design. The arrows trace requests toward storage.

**Predict first.** Ani can push code and has the Viewer role in the proposed application. She sends a request to change task 1. Where must that request stop?

**A · Local file.** Երկու հրամաններն էլ բացում են նույն տեղային ֆայլը։ Գործարկման իրավունքը և բազայի ֆայլի հասանելիությունը կախված են համակարգչի կարգավորումներից։ Tracker-ը առանձին հաշիվներ չունի։ Հետևաբար նկարում Անիի և Արամի անուններով մուտքի ստուգում չկա։

**B · Proposed service.** **Client**-ը սերվերին հարցում ուղարկող ծրագիրն է։ Երկու համակարգիչներն էլ հարցումն ուղարկում են ծառայությանը։ Տվյալների բազան պահվում է ծառայության համակարգչում։ Եթե իրավունքը բացակայում է, սերվերը պետք է մերժի հարցումը նախքան գրառումը փոխելը։

**Answer** — Stop at `Check access`. Reject the Viewer edit. Ask another authorized member to read the original status. Check that Ani can still read it.

## Change one condition

| Change | Expected result for a Red task |
|---|---|
| Ani becomes a GitHub Admin and remains a Red Viewer. | Deny edit. |
| Ani becomes a Red Editor and loses GitHub access. | Allow edit. |
| Ani has only a Blue Administrator role. | Deny Red access. |

Կոդը խմբագրելու իրավունքը վերաբերում է պահոցին։ Ծրագրի ներսում գործողությունը որոշվում է տվյալ թիմի կանոններով։ Այս երեք դեպքերը ապագա ծառայության ստուգման պլան են։

[Local implementation](../../projects/assignment-tracker/solution/tracker.py) · [Source register · SHIP-03, SHIP-04, SHIP-05, SHIP-09](../../SOURCES.md)
