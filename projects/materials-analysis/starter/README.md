# Materials analysis · Starter

Starter-ը կարդում է CSV ֆայլը և ստուգում դրա կառուցվածքը։ Այն հաշվում է առկա տողերն ու դատարկ չափումները յուրաքանչյուր փուլի համար։ Բաց թողնված ամբողջ տողը այս հաշվետվության մեջ չի հաշվվում որպես դատարկ տող։ Դիրքերի համադրումը կատարում է ամբողջական տարբերակը։

## Setup, run and test

1. In a POSIX shell, start in the parent `materials-analysis` directory. Check Python 3.12.

   ```sh
   python3 --version
   ```

2. Run the inventory and the tests.

   ```sh
   python3 -m starter.analysis data/synthetic_stress.csv
   python3 -m unittest discover -s starter/tests -v
   ```

   ```text
   Synthetic dataset
   before: 6 rows, 6 measured, 0 blank
   after: 6 rows, 5 measured, 1 blank
   ```

## Code

`load()` ֆունկցիան յուրաքանչյուր փուլի համար վերադարձնում է չափումներն ըստ դիրքի։ Եթե երկու թվային դաշտերն էլ դատարկ են, տվյալ դիրքի արժեքը `None` է։ Եթե դաշտերից միայն մեկն է դատարկ, մուտքային ֆայլը թերի է։ Սխալի հաղորդագրությունը ցույց է տալիս տողի համարը։

[Starter CLI](analysis.py) · [Shared CSV reader](../measurements.py) · [Validation tests](tests/test_analysis.py)
