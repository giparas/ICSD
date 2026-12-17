"""try/except, raise, custom exceptions, a tiny calculator, for-loop internals."""
from operator import add, sub, mul, truediv


class NegativeGradeError(ValueError):
    pass


def check_grade(g):
    if g < 0:
        raise NegativeGradeError(f"{g} is negative")
    if g > 10:
        raise ValueError(f"{g} is above 10")
    return g


def safe_inverse(x):
    try:
        return 1 / x
    except ZeroDivisionError:
        return float("inf")


def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None


OPS = {"+": add, "-": sub, "*": mul, "/": truediv}


def calc(expression):
    """'3 * 4' -> 12. Can fail in four different ways."""
    try:
        left, op, right = expression.split()
        return OPS[op](float(left), float(right))
    except KeyError:
        return "unknown operator"
    except ValueError:
        return "bad number or wrong format"
    except ZeroDivisionError:
        return "division by zero"


def my_for(iterable, action):
    it = iter(iterable)
    while True:
        try:
            x = next(it)
        except StopIteration:
            return
        action(x)


if __name__ == "__main__":
    for g in (7, -1, 12):
        try:
            print("ok", check_grade(g))
        except NegativeGradeError as e:     # more specific first
            print("negative:", e)
        except ValueError as e:
            print("value:", e)

    print(safe_inverse(4), safe_inverse(0), safe_int("42"), safe_int("ICSD"))
    for e in ["3 * 4", "3 ^ 4", "x + 1", "5 / 0", "1 +"]:
        print(f"{e!r:8} -> {calc(e)}")
    my_for("abc", print)
