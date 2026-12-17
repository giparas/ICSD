"""Classic loop patterns. Each one is small enough to rewrite from memory."""


def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def find_index(items, target):
    """Linear search, -1 if not there."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def my_max(items):
    best = items[0]
    for x in items[1:]:
        if x > best:
            best = x
    return best


def basket_total(basket):
    total = 0
    for name, qty, price in basket:     # unpacking inside the for
        total += qty * price
    return total


def sum_until_sentinel(values, sentinel=-1):
    """Same as reading input() until -1, but with a list so it runs on its own."""
    total = 0
    for v in values:
        if v == sentinel:
            break
        if v < 0:
            continue                   # skip other negatives
        total += v
    return total


def hailstone(n):
    """Collatz: halve if even, 3n+1 if odd. Returns the number of steps to reach 1."""
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


if __name__ == "__main__":
    print(count_vowels("Information Systems"))
    print([n for n in range(30) if is_prime(n)])
    print(find_index([4, 7, 1], 1), find_index([4, 7, 1], 9))
    print(my_max([3, 9, 2]))
    print(basket_total([["milk", 2, 1.2], ["bread", 1, 0.9]]))
    print(sum_until_sentinel([5, 3, -4, 2, -1, 100]))
    print(hailstone(10))
    for i in range(10, 0, -2):
        print(i, end=" ")
    print()
