"""Account / CheckingAccount, class vs instance attributes, special methods."""
from math import gcd


class Account:
    interest = 0.02

    def __init__(self, holder):
        self.holder = holder
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return self.balance

    def __repr__(self):
        return f"Account({self.holder!r}, balance={self.balance})"


class CheckingAccount(Account):
    withdraw_fee = 1
    interest = 0.01

    def withdraw(self, amount):
        return Account.withdraw(self, amount + self.withdraw_fee)


class Rational:
    def __init__(self, n, d):
        g = gcd(n, d)
        self.n, self.d = n // g, d // g

    def __add__(self, other):
        return Rational(self.n * other.d + other.n * self.d, self.d * other.d)

    def __mul__(self, other):
        return Rational(self.n * other.n, self.d * other.d)

    def __str__(self):
        return f"{self.n}/{self.d}"

    def __repr__(self):
        return f"Rational({self.n}, {self.d})"


class Counter:
    """Counts 0..limit-1 then wraps around. Returns True when it wraps."""

    def __init__(self, limit):
        self.limit, self.value = limit, 0

    def tick(self):
        self.value = (self.value + 1) % self.limit
        return self.value == 0

    def __str__(self):
        return f"{self.value:02d}"


class Clock:
    def __init__(self):
        self.minutes, self.hours = Counter(60), Counter(24)

    def tick(self):
        if self.minutes.tick():
            self.hours.tick()

    def __str__(self):
        return f"{self.hours}:{self.minutes}"


if __name__ == "__main__":
    a, b = Account("Ann"), CheckingAccount("Bob")
    a.deposit(100); b.deposit(100)
    print(a.withdraw(10), b.withdraw(10), Account.withdraw(a, 5))

    Account.interest = 0.04         # every Account without its own value
    a2 = Account("Cid")
    a2.interest = 0.1               # only a2
    print(a.interest, a2.interest, b.interest)

    for winner in [a, b]:           # polymorphism
        winner.deposit(5)
    print([a, b])
    print(hasattr(a, "balance"), getattr(a, "holder"))

    x = Rational(1, 2) + Rational(1, 3)
    print(x, repr(x), Rational(2, 3) * Rational(3, 4))

    c = Clock()
    for _ in range(61):
        c.tick()
    print(c)
