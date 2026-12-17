"""Indexing, slicing, string methods, list methods, tuples."""

text = "Information Systems"
print(text[0], text[-1], text[:5], text[-5:], text[::-1], repr(text[11:7]))
print(len(text), text.count("s"), text.find("Sys"), text.find("zzz"))
print(text.upper(), text.lower().title(), text.split(), "-".join(["a", "b", "c"]))
print(repr("  pad  ".strip()), "ICSD".center(10, "*"))
print(ord("A"), chr(97), "\u20ac", 4 * "la")

try:
    text[1] = "M"
except TypeError as e:
    print("TypeError:", e)

nums = [5, 3, 8]
nums.append(1)
nums.insert(0, 9)
print(nums)                       # [9, 5, 3, 8, 1]
last = nums.pop()
first = nums.pop(0)
print(last, first, nums)          # 1 9 [5, 3, 8]

x = nums.sort()           # sorts in place, returns None
print(x, nums, sorted([3, 1, 2], reverse=True))

a = [1, 2]
b = a + [3]               # new list
print(id(a) == id(b), 2 in a, a.index(2))

matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][2])

t = (10, "a")
print(type((32)), type((32,)))
q, r = divmod(10, 3)
q, r = r, q
print(q, r)
