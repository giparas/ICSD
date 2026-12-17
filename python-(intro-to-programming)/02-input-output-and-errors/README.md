# Input, output and errors

## print

`print("a is:", a)` puts a space between things on its own. You can change that with `sep` and the newline at the end with `end`:
`print("a", "b", sep="-", end="!")` -> `a-b!`

Escapes: `\n` new line, `\t` tab, `\\` an actual backslash, `\'` and `\"`.
Careful with windows paths, `'C:\name'` has a `\n` in it. Put an `r` in front (`r'C:\name'`) and it ignores escapes.

## input

`input()` gives you a string. Always. Even if you typed 5.

```python
age = int(input("Age: "))
```

* `int(3.7)` is 3, it just cuts the decimals off, no rounding
* `int("ICSD")` -> ValueError
* `"Hi " + 5` -> TypeError, do `str(5)` or use commas in print

## f-strings

The format is `{thing:fill align width .precision type}`, looks scary but:

```python
a = 3.14159
f"{a:.2f}"      # '3.14'
f"{a:10.3f}"    # '     3.142'  (10 wide)
f"{a:#<10.2f}"  # '3.14######'  (fill with #, stick to the left)
```

You'll also see `'{:10.3f}'.format(a)` and `'%10.3f' % a`, same idea older syntax.

## Errors

There's 3 kinds:
* **syntax**: python won't even start, like `prin(...)` or `print(5))`
* **runtime**: crashes while running, `17/0` (ZeroDivisionError), a name that doesn't exist (NameError)
* **logic**: runs fine, answer is wrong. The worst one because nobody tells you

Also the shortcuts `+= -= *= /= //= %= **=`

code -> [io_and_errors.py](io_and_errors.py)
