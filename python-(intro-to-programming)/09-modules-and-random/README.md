# Modules and random

```python
import math              # math.sqrt(2)
import math as m         # m.sqrt(2)
from math import sqrt, pi
```

`dir(math)` shows everything inside and `help(math.floor)` explains something.

## math

`sqrt`, `pow` (gives a float, `**` doesn't always), `floor`, `ceil`, `pi`.
`sin` and `cos` want radians not degrees, so `math.radians(30)` first.

## random

* `random()` float from 0 up to (not including) 1
* `randint(a, b)` an int, and b IS included, not like range
* `uniform(a, b)` float between a and b
* `choice(lst)` picks one
* `shuffle(lst)` mixes the list itself, returns None
* `seed(n)` same "random" numbers every time, nice for testing

## statistics

`statistics.mean()` and `statistics.median()`. If there's an even amount of numbers the median is the average of the middle two.

code -> [modules_and_random.py](modules_and_random.py)
