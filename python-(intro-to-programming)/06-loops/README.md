# Loops

## while

Keeps going while the condition is true. Something inside has to change it or it never ends (been there).

```python
total = 0
n = int(input())
while n != -1:          # -1 = stop
    total += n
    n = int(input())
```

## for

Goes over anything you can go over, strings, lists, ranges, dicts...

`range(stop)`, `range(start, stop)`, `range(start, stop, step)` and again it stops BEFORE stop.

```python
for i in range(10, 0, -2):    # 10 8 6 4 2
    print(i)
```

## break / continue

* `break` = get out of the loop
* `continue` = skip the rest of this round, go to the next one

## Things you'll write a million times

counting, summing, finding the biggest, searching for something, reading until a stop value, adding up `[name, qty, price]` lists. They're all in the .py file, worth writing them yourself without looking.

## List comprehensions

A shortcut for "make a list with a loop":

```python
squares = [x * x for x in range(10) if x % 2 == 0]
```

is the same as

```python
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x * x)
```

code -> [loops.py](loops.py)
