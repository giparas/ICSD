"""Functions as arguments, as return values, lambdas, decorators, map/filter/reduce."""
from functools import reduce
from operator import add, mul


def sum_sequence(n, term):
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total


def apply_to_sequence(n, term, op, start):
    """Generalised: combine term(1)..term(n) with any op."""
    result = start
    for k in range(1, n + 1):
        result = op(result, term(k))
    return result


def make_adder(n):
    def add_n(x):
        return x + n
    return add_n


def compose(f, g):
    return lambda x: f(g(x))


def improve(update, close, guess=1):
    """Keep updating the guess until it's close enough."""
    while not close(guess):
        guess = update(guess)
    return guess


def approx_eq(a, b, tol=1e-12):
    return abs(a - b) < tol


def golden_ratio():
    return improve(lambda x: 1 / x + 1, lambda x: approx_eq(x * x, x + 1))


def shout(func):
    def wrapper(*args):
        return str(func(*args)).upper() + "!"
    return wrapper


@shout
def greet(name):
    return "hello " + name


if __name__ == "__main__":
    square = lambda x: x * x
    print(sum_sequence(5, square))
    print(apply_to_sequence(5, lambda k: k, mul, 1))      # 5! = 120
    print(apply_to_sequence(5, square, add, 0))           # 55
    add3 = make_adder(3)
    print(add3(4), compose(square, add3)(1))              # 7 16
    print(golden_ratio())
    print(greet("icsd"))

    nums = range(1, 11)
    print(list(map(square, nums)))
    print(list(filter(lambda x: x % 2 == 0, nums)))
    print(reduce(add, nums))
    print(sorted(["pear", "fig", "banana"], key=len))
    piecewise = lambda x: x if x >= 0 else -x
    print(piecewise(-7))
