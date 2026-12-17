# What does this print?

Little bits of code where the output isn't what you'd guess. These are the ones that got me or almost did.

| Code | Answer | Why |
|---|---|---|
| `-3**2` | `-9` | `**` before the minus |
| `2**3**2` | `512` | `**` goes right to left |
| `7/2`, `7//2`, `7%2` | `3.5`, `3`, `1` | `/` is always float |
| `int(3.7)` | `3` | cuts, doesn't round |
| `int("ICSD")` | ValueError | not a number |
| `s[1] = 'M'` (s is a string) | TypeError | strings can't change |
| `"ICSD"[6]` | IndexError | too far |
| `text[11:7]` | `''` | empty, no error |
| `x = l.sort()` | x is None | sort works on the list itself |
| `x = f()`, f has no return | None | no return = None |
| `(32)` vs `(32,)` | int vs tuple | the comma |
| `bool("")`, `bool(0.0)`, `bool(-1)` | False, False, True | empty/zero = False |
| `0 and 5`, `0 or "x"` | `0`, `'x'` | they give back the value |
| `f(thing="x", "y")` | SyntaxError | positional after keyword |
| `def f(a, b=1, c):` | SyntaxError | default before non-default |
| a function's variable used outside it | NameError | scope |
| `print(print(1))` | 1 then None | print returns None |
| `print('C:\name')` | new line after C: | `\n`, use `r''` |
| `f.write("a"); f.write("b")` | ab | no newline from write |
| `open("f.txt", "w")` on a file you had | it's empty now | use "a" |
| `random.randint(1, 10)` | can give 10 | both ends included |
| `b = a; b.append(1)` | a changed too | same list |
| `1 == True`, `12 + True` | True, 13 | bools are numbers |

Cover the middle column and try first, then run it.
