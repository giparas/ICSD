# Functions and scope

```python
def area(radius, pi=3.14):
    return pi * radius ** 2

area(2)
area(radius=2, pi=3.14159)
```

`radius` and `pi` in the def are **parameters**, the `2` you pass when calling is the **argument**. People mix them up all the time.

* Writing the def doesn't run anything. Only calling it does
* Forget an argument -> TypeError
* No return? It returns None. So `x = print_add(1, 2)` prints 3 but x is None

## Stuff that gives SyntaxError

* keyword before positional: `f(thing="hat", "Lilly")`
* a default before a non-default: `def f(a, b=1, c):`

## Scope

Each time you call a function it gets its own little space (a frame) for its variables. Python looks there first, then in the global one.

* Variables made inside a function don't exist outside -> NameError
* You can READ a global inside a function, but to CHANGE it you need `global counter` at the top
* `id(x)` = where the thing lives in memory

## print vs return

`abs(-2)` just gives back a value. `print` actually does something (shows text) and gives back None. Which is why this is a classic trick question:

```python
print(print(1), print(2))
# 1
# 2
# None None
```

## Docstrings

The `"""text"""` under the def explains what it does and `help(f)` shows it. If you put `>>>` examples in there you can run `python -m doctest -v file.py` and it checks them for you, pretty cool.

code -> [functions_and_scope.py](functions_and_scope.py)
