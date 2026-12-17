# Classes and objects

Class = the blueprint. Object (instance) = one thing built from it.

```python
class Account:
    interest = 0.02                  # shared by every account

    def __init__(self, holder):      # runs when you do Account("Ann")
        self.holder = holder         # each account has its own
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        return self.balance
```

`self` is just the object you called the method on. `a.deposit(10)` is the exact same as `Account.deposit(a, 10)`.

## Where python looks for stuff

the object -> its class -> the parent class

* `Account.interest = 0.04` changes it for every account (that doesn't have its own)
* `a.interest = 0.1` only for `a`, and now it hides the class one

Class names in `CamelCase`, and `_something` means "private, don't touch".

## Inheritance

```python
class CheckingAccount(Account):
    withdraw_fee = 1
    def withdraw(self, amount):
        return Account.withdraw(self, amount + self.withdraw_fee)
```

You only rewrite what's different, the rest comes from the parent.

## Polymorphism

Fancy word for: if it has a `deposit` method, `winner.deposit(5)` works. Python doesn't check what class it is.

## Special methods (the double underscore ones)

* `__str__` what `print(x)` shows
* `__repr__` what the shell shows
* `__len__` for `len(x)`
* `__getitem__` for `x[i]`
* `__add__`, `__mul__` for `x + y`, `x * y`

code -> [classes.py](classes.py)
