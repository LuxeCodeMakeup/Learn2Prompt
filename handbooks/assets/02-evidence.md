# Design a check that can fail

Թիմակիցը պահանջում է միայն բաց առաջադրանքների նույնացուցիչները՝ աճման կարգով։ Ստուգումը կարելի է բաժանել երեք հարցի։ Ճի՞շտ տողերն են ընտրված։ Ճի՞շտ է դրանց կարգը։ Պատասխանը հարմար է անմիջապես որպես մուտք օգտագործելու համար։

| Illustrative output | Correct members? | Correct order? | Exact match to `1,3`? |
|---|---|---|---|
| `1,2,3` | No: 2 is done | Yes | No |
| `3,1` | Yes | No | No |
| `IDs: 1,3` | Yes | Yes | No: extra text |
| `1,3` | Yes | Yes | Yes |

Առանձին դաշտերը ցույց են տալիս՝ ինչն է սխալվել։ Ընդհանուր միավորը հաշվվում է նախապես ընտրված կանոնով։ Եթե հաջորդ ծրագիրը պահանջում է ճշգրիտ տող, ավելորդ բառը կարող է խանգարել նրան։ Եթե պատասխանն օգտագործելու է մարդը, նա կարող է ընտրել այլ չափանիշ։ Այդ ընտրությունն արեք փորձից առաջ։

## Repeat the scoring by hand or in Python

```python
expected = ["1", "3", "ASK_OWNER", "1,3"]
v1 = ["1", "2,3", "3", "1,2,3"]
v2 = ["1", "3", "ASK_OWNER", "ASK_OWNER"]

for outputs in (v1, v2):
    assert len(outputs) == len(expected)
    hits = [out.strip() == key for out, key in zip(outputs, expected)]
    print(hits, sum(hits), "/", len(expected))
```

**Expected output**

```text
[True, False, False, False] 1 / 4
[True, True, True, False] 3 / 4
```

**Transfer check.** Հիմա պատկերացրեք, որ մուտքում երկու մասնակիցներն էլ միայն ավարտված առաջադրանքներ ունեն։ Նույն թիմային հարցման ճիշտ ելքը կլինի `NONE`։ Եթե օգնականը վերադարձնի `1,3`, պարզեք՝ նա նոր մուտքի՞ց է ընտրել տողերը, թե՞ կրկնել է ձեռնարկի նախորդ պատասխանը։
