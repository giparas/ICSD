"""Rational numbers behind an abstraction barrier, stored two different ways."""
from math import gcd

# ---- representation 1: a list --------------------------------------------


def rational(n, d):
    g = gcd(n, d)
    return [n // g, d // g]


def numer(x):
    return x[0]


def denom(x):
    return x[1]


# ---- everything below uses ONLY rational / numer / denom ------------------


def add_rational(x, y):
    return rational(numer(x) * denom(y) + numer(y) * denom(x), denom(x) * denom(y))


def mul_rational(x, y):
    return rational(numer(x) * numer(y), denom(x) * denom(y))


def eq_rational(x, y):
    return numer(x) * denom(y) == numer(y) * denom(x)


def inverse_rational(x):
    return rational(denom(x), numer(x))      # NOT [x[1], x[0]]


def to_str(x):
    return f"{numer(x)}/{denom(x)}"


def demo():
    half, third = rational(1, 2), rational(1, 3)
    print(to_str(add_rational(half, third)), to_str(mul_rational(half, third)))
    print(to_str(inverse_rational(rational(6, 8))), eq_rational(rational(2, 4), half))


demo()

# ---- representation 2: closures, swap it in and nothing above changes -----


def pair(a, b):
    def get(i):
        return a if i == 0 else b
    return get


def select(p, i):
    return p(i)


def rational(n, d):          # redefining it on purpose
    g = gcd(n, d)
    return pair(n // g, d // g)


def numer(x):
    return select(x, 0)


def denom(x):
    return select(x, 1)


print("same results with functions instead of lists:")
demo()
print(select(pair(3, 4), 0) == 3)
