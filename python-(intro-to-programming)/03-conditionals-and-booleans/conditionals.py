"""if/elif/else, truthiness and short-circuit evaluation."""


def classify(grade):
    if grade >= 8.5:
        return "excellent"
    elif grade >= 5:
        return "pass"
    else:
        return "fail"


def sign(x):
    """Piecewise function written with elif."""
    if x > 0:
        return 1
    elif x < 0:
        return -1
    return 0


for g in (9, 6.5, 4):
    print(g, classify(g))

print([sign(v) for v in (-4, 0, 7)])
print([bool(v) for v in (0, 0.0, "", None, [], -1, "0", [0])])

# short circuit returns the deciding value
print(0 and 5, 3 and 5, 0 or "x", None or 0)

x = 0
print(x != 0 and 10 / x > 1)   # False, no ZeroDivisionError

n = 7
print("even" if n % 2 == 0 else "odd")
print("ICSD" == "IC" + "SD", "ICSD" == "ic" + "sd")
