# Dictionaries and sets

## Dictionaries

key -> value. Like a real dictionary, word -> meaning.
Keys can't be things that change (so int, str, tuple yes, list no). Values can be whatever.

```python
d = {"alice": 1, "bob": 2}
d["carol"] = 1          # adds, or updates if it's already there
del d["bob"]            # or d.pop("bob")
d.get("zed", 0)         # 0 instead of crashing with KeyError
"alice" in d            # looks at the KEYS only
```

Going through one: `for k in d`, `for v in d.values()`, `for k, v in d.items()` (this one you'll use the most).

## Sets

A bag with no duplicates and no order.

`len(set(day1 + day2))` = how many different people came on both days. Easy.

* `a & b` in both
* `a | b` in either
* `a - b` in a but not b
* `a ^ b` in one but not both

`add(x)`, `remove(x)` (KeyError if it isn't there).
Watch out, `{}` is an empty DICT. Empty set is `set()`.

code -> [dicts_and_sets.py](dicts_and_sets.py)
