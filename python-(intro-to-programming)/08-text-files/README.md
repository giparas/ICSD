# Text files

```python
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

Just always use `with`. It closes the file for you, otherwise you need `f.close()` and you will forget.

## Modes

* `r` read (default). File has to exist
* `w` write. **Wipes the file first**, lost stuff to this before
* `a` append, adds to the end and keeps what was there
* `x` create, errors if the file is already there
* `b` binary, `t` text, `+` read and write

## Writing

`f.write("a")` doesn't add a new line, you put `\n` yourself.
`print("a", file=f)` does, like normal print.

## Reading

* `f.read()` all of it as one string
* `f.readline()` one line, gives `''` when there's nothing left
* `f.readlines()` a list with every line
* `for line in f:` the best one honestly
* `f.seek(0)` back to the start

Every line has a `\n` at the end, so `strip()` before you turn it into a number.

code -> [text_files.py](text_files.py)
