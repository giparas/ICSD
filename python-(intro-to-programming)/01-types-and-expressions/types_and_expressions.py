"""Types, operators and precedence. Run it and compare with what you expected."""
from operator import add, mul, truediv, sub

print(type(42), type(3.0), type(True), type("hi"), type(None))

# / always floats, // and % are the integer pair
print(7 / 2, 7 // 2, 7 % 2)        # 3.5 3 1
print(-7 // 2, -7 % 2)             # -4 1 (floor division rounds DOWN)

# precedence traps
print(-3 ** 2)                     # -9
print(2 ** 3 ** 2)                 # 512
print(2 ** -1)                     # 0.5

# bools are ints
print(12 + True, 1 == True, 1 == "True")   # 13 True False

# floats are not exact
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)         # 0.30000000000000004 False

# infix vs call form
print(3 / 3 * 2, mul(truediv(3, 3), 2))
print(add(4, max(pow(6, abs(-2)), mul(4, 8))))   # 40

# multiple assignment evaluates the whole right side first
x, y = 1, 2
x, y = y, x
print(x, y)                        # 2 1
print(sub(10, 4))
