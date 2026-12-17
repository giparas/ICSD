# Strings, lists, tuples

All 3 are sequences. They have a length (`len`) and you grab stuff by index, starting from **0**.
`s[-1]` is the last one. Going past the end -> IndexError.

## Slicing

`[start:end:step]` and it stops BEFORE end.

```python
text = "Information Systems"
text[:5]      # 'Infor'
text[-5:]     # 'stems'
text[::-1]    # backwards
text[11:7]    # ''  no error, just empty
```

## Strings

* `+` glues, `*` repeats (`4 * 'la'`)
* `ord('A')` = 65 and `chr(65)` = 'A'
* you CAN'T change them, `s[1] = 'M'` is a TypeError. Methods give you a new string so you have to do `s = s.lower()` or nothing happens
* methods to know: `count`, `find` (-1 if not found), `startswith`, `endswith`, `isalpha`, `isdigit`, `join`, `replace`, `split`, `strip`, `upper`, `lower`, `title`, `center`

## Lists

Can change, can mix types, can have lists inside (`m[1][2]`).

* adding: `append(x)`, `insert(0, x)`, `extend(other)`
* `a + b` makes a NEW list
* removing: `pop()` / `pop(i)` (gives you the item back), `del l[i]`, `remove(x)`, `clear()`
* finding: `x in l`, `l.index(x)` (ValueError if missing), `l.count(x)`
* sorting: `l.sort()` changes the list and returns **None**. `sorted(l)` gives you a new one. Mixing these up is a classic

## Tuples

Lists you can't change. `(32)` is just 32, `(32,)` is a tuple, the comma is what matters.
`q, r = divmod(10, 3)` unpacks, and `a, b = b, a` swaps without a temp variable.

code -> [sequences.py](sequences.py)
