# Mutable data

Can change: `list`, `dict`, `set`, objects you make.
Can't change: `int`, `float`, `str`, `bool`, `tuple`, `range`.

## Aliasing (this one bites)

`b = a` does NOT copy anything. Its two names for the same list. Change one, "both" change.

```python
a = [1, 2, 3]
b = a          # same list
c = a[:]       # actual copy (list(a) works too)
b.append(4)
a              # [1, 2, 3, 4]  surprise
c              # [1, 2, 3]
```

And `[:]` copies are shallow, lists inside the list are still shared.

## == vs is

`==` same value. `is` literally the same object.

## += vs = +

`lst += [x]` changes the list (so the alias sees it too).
`lst = lst + [x]` makes a new list (the alias doesn't).

## nonlocal

If a function inside a function wants to CHANGE the outer variable you need `nonlocal`, otherwise python thinks you're making a new local one. You can build a whole bank account with this (see the .py).

## Sorting and searching

* `sort()`, `sort(reverse=True)`, `sort(key=abs)`. Lists and strings compare like words in a dictionary
* linear search: check one by one, up to N steps
* binary search: about log2(N) steps but the list HAS to be sorted

## dicts and sets again

Dict keys and set items can't be mutable, tuple ok, list no.

code -> [mutable_data.py](mutable_data.py)
