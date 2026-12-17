"""Base cases, tail recursion, mutual recursion, tree recursion. No loops in here on purpose."""


def fact(n):
    return 1 if n == 0 else n * fact(n - 1)


def fact_tail(n, total=1):
    if n == 0:
        return total
    return fact_tail(n - 1, total * n)


def sum_digits(n):
    return n if n < 10 else n % 10 + sum_digits(n // 10)


def contains_digit(n, d):
    if n < 10:
        return n == d
    return n % 10 == d or contains_digit(n // 10, d)


def is_even(n):
    return True if n == 0 else is_odd(n - 1)


def is_odd(n):
    return False if n == 0 else is_even(n - 1)


def is_even_single(n):
    """Mutual recursion folded into one function: two steps at a time."""
    if n == 0:
        return True
    if n == 1:
        return False
    return is_even_single(n - 2)


def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def hanoi(n, start, end):
    """Print the moves to take n disks from peg start to peg end (pegs 1, 2, 3)."""
    if n == 0:
        return
    other = 6 - start - end
    hanoi(n - 1, start, other)
    print(f"disk {n}: {start} -> {end}")
    hanoi(n - 1, other, end)


def print_lines(n, text="I will practice recursion"):
    if n == 0:
        return
    print_lines(n - 1, text)
    print(f"{n}. {text}")


def reverse(s):
    return s if len(s) <= 1 else reverse(s[1:]) + s[0]


if __name__ == "__main__":
    print(fact(5), fact_tail(5), sum_digits(2026), contains_digit(2026, 6))
    print(is_even(10), is_odd(7), is_even_single(9))
    print([fib(i) for i in range(10)])
    hanoi(3, 1, 3)
    print_lines(3)
    print(reverse("recursion"))
