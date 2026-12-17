# Recursion

A function that calls itself with a smaller problem. Always needs 2 things:

1. **base case**: the easy one you answer straight away, no more calls
2. **recursive step**: make the problem smaller, call yourself, use what comes back

```python
def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)
```

No base case (or never reaching it) = RecursionError.

## Types

* **tail recursion**: the call to itself is the very last thing, you carry the answer along in a parameter like `fact_tail(n, total=1)`
* **mutual recursion**: `is_even` calls `is_odd` calls `is_even`... you can always squash them into one function
* **tree recursion**: calls itself more than once each time. `fib(n)` and towers of hanoi

## Recursion or loop?

Anything you do with one you can do with the other.
Recursion is shorter and easier to prove right, loops use less memory because every call makes a new frame.

## How I think about it

Don't try to follow every single call in your head, you'll lose it. Just trust that the smaller call works and check two things: is the base case right, and does my step use the smaller answer correctly. That's it.

code -> [recursion.py](recursion.py)
