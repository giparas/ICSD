# Exceptions

When something breaks while running, python "raises" an exception. If nobody catches it the program dies and prints the stack trace (the list of calls that got you there, the real error is at the bottom).

## Catching

```python
try:
    n = int(input("Number: "))
    print(10 / n)
except ValueError:
    print("thats not a number")
except ZeroDivisionError as e:
    print("can't divide by zero:", e)
```

The first `except` that matches wins, so put the specific ones on top.

## Raising your own

```python
raise ValueError("grade must be 0-10")
```

And you can make your own type: `class NegativeGradeError(Exception): pass`

Almost every error comes from `Exception`, which comes from `BaseException`.

## if or try?

You can check before with an if, or just try it and catch. try/except is nicer when there's a lot of ways it can fail, like a calculator reading input (KeyError, ValueError, ZeroDivisionError, IndexError all at once).

## Cool thing

A for loop is actually a while loop + an exception:

```python
it = iter([1, 2, 3])
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

code -> [exceptions.py](exceptions.py)
