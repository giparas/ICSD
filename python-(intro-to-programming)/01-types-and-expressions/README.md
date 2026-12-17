# Types and expressions

Everything in python is a value and every value has a type. If you're not sure, just ask it with `type(x)`.

* `int` -> `42`, can be as big as you want
* `float` -> `3.14` or `2.34E-6` (= 0.00000234). Not exact btw, `0.1 + 0.2` is NOT `0.3`
* `bool` -> `True` / `False`, which are secretly 1 and 0 so `12 + True` gives 13 lol
* `str` -> `'hi'` or `"hi"`, same thing
* `None` -> nothing. Its what a function gives back when it has no return

## Operators

`+ - * /` you know. Then:
* `//` integer division (how many times it fits)
* `%` the remainder
* `**` power

`/` ALWAYS gives a float, even `4/2` is `2.0`. And if one side is a float the whole thing is a float.

## Who goes first

brackets -> `**` -> minus sign -> `* / // %` -> `+ -` -> comparisons -> `not` -> `and` -> `or`

The annoying part is `**` goes right to left and it beats the minus sign:

```python
-3**2      # -9 not 9
2**3**2    # 512, because its 2**9
2**-1      # 0.5
```

## Variables

Letters, digits and `_`, can't start with a digit and can't be a keyword (`break = 3` = error).
`=` does the right side first and then stores it, thats why `radius = radius + 1` isn't nonsense.

## Every operator is secretly a function

`2 + 3` is the same as `add(2, 3)` from the `operator` module. Python does the function part first, then the arguments left to right, then calls it.
`3/3*2` is `mul(truediv(3, 3), 2)`. Good practice to convert between the two.

code -> [types_and_expressions.py](types_and_expressions.py)
