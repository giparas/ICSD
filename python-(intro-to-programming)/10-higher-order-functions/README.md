# Higher-order functions

This is where it gets weird. Functions are values, same as numbers. You can pass them to other functions, return them, put them in variables.
A function that takes or gives back a function = higher-order function.

## Giving a function to a function

```python
def sum_sequence(n, term):
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total

sum_sequence(5, lambda x: x * x)   # 1+4+9+16+25 = 55
```

Same loop works for squares, cubes, whatever. You just swap `term` instead of copy pasting the whole thing.

## Getting a function back

A function inside a function can see the outer one's variables, even after the outer one is done. That's a closure.

```python
def make_adder(n):
    def add(x):
        return x + n
    return add

add3 = make_adder(3)
add3(4)        # 7
```

## lambda

`lambda x: x * x` a tiny function with no name. One expression, no return keyword.

## Decorators

```python
@shout
def greet(): ...
```

is literally just `greet = shout(greet)`. Thats it, nothing magic.

## Built in ones

`map(f, list)` and `filter(f, list)` (wrap them in `list()` to actually see the result), `reduce` from `functools`, and `sorted`/`max`/`min` with `key=`.

code -> [higher_order.py](higher_order.py)
