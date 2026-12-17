# Conditionals and booleans

## What counts as True

Pretty much everything. Only these are False: `0`, `0.0`, `""`, `[]`, `{}`, `None`.
So `bool(-1)` is True and `bool("0")` is also True (its a non empty string).

## Comparing

`> < >= <= == !=` and they all give True or False.
`"ICSD" == "IC" + "SD"` is True but `"ICSD" == "ic" + "sd"` isn't, capitals matter.

## if / elif / else

```python
if grade >= 8.5:
    print("excellent")
elif grade >= 5:
    print("pass")
else:
    print("fail")
```

Don't forget the `:` and keep the indent the same (4 spaces). Tabs + spaces mixed = IndentationError.
Only the first one that's true runs, the rest get skipped.

One line version: `x if x >= 0 else -x`

## and / or / not

`not` is strongest, then `and`, then `or`.

They're lazy, `and` stops as soon as something is false and `or` stops as soon as something is true. And they give you back *that value*, not always True/False:

```python
0 and 5      # 0
3 and 5      # 5
0 or "x"     # 'x'
```

This is why `x != 0 and 10 / x > 1` never crashes, if x is 0 it doesn't even look at the division.

code -> [conditionals.py](conditionals.py)
