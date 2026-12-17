"""def, return, defaults, keyword arguments, global vs local.

Run the doctests with:  python -m doctest -v functions_and_scope.py
"""

counter = 0


def describe(thing, owner, color="black"):
    """
    >>> describe("hat", "Lilly")
    "Lilly's black hat"
    >>> describe(owner="Nick", thing="pen", color="red")
    "Nick's red pen"
    """
    return f"{owner}'s {color} {thing}"


def print_add(a, b):
    print(a + b)          # prints, but returns None


def bump():
    global counter        # without this line, counter += 1 is an UnboundLocalError
    counter += 1


def height_traveled(t, g=9.81):
    """Distance fallen after t seconds.

    >>> height_traveled(2)
    19.62
    """
    return round(0.5 * g * t ** 2, 2)


if __name__ == "__main__":
    print(describe("hat", "Lilly"))
    x = print_add(1, 2)
    print("x is", x)
    bump(); bump()
    print("counter is", counter)
    print(print(1), print(2))
    print(height_traveled(2), height_traveled(2, g=1.62))   # earth vs moon
