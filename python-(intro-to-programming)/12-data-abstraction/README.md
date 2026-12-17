# Data abstraction

Basically: group some values into one "thing" and only ever touch it through a couple of functions.

* a **constructor** makes it: `rational(n, d)`
* **selectors** read it: `numer(x)`, `denom(x)`

Then everything else (adding, multiplying, printing) uses ONLY those. Never `x[0]` directly.

## The barrier

```
  code that uses rationals     add_rational, mul_rational, print_rational
 -------------------------------------------------------------------------
  rational, numer, denom       the only ones that know how it's stored
 -------------------------------------------------------------------------
  how it's stored              a list? a tuple? a function? who cares
```

Point is you can change the bottom (list -> function) and nothing above breaks.
Doing `[x[1], x[0]]` instead of `rational(denom(x), numer(x))` is "breaking the barrier", it works until you change how it's stored and then everything breaks.

## When is it correct

When `numer(rational(n, d)) == n` (after simplifying with gcd). How it's stored doesn't matter.

## Pairs out of functions

You don't even need lists, a closure can hold 2 values:

```python
def pair(a, b):
    def get(i):
        return a if i == 0 else b
    return get
```

Mind blown the first time.

code -> [rationals.py](rationals.py)
