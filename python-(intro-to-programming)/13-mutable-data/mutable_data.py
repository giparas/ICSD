"""Aliasing, shallow copies, nonlocal, selection sort and binary search."""


def make_account(balance):
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance -= amount
        return balance
    return withdraw


def selection_sort(items, key=lambda x: x):
    items = items[:]
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if key(items[j]) < key(items[smallest]):
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items


def bin_search(items, target):
    """Index of target in a SORTED list, or -1."""
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


if __name__ == "__main__":
    a = [1, 2, [3, 4]]
    b = a
    c = a[:]
    b.append(5)
    c[2][0] = 99            # shallow copy: the inner list is shared
    print(a, c, a == c, a is b, a is c)

    lst = [1]
    alias = lst
    lst += [2]              # in place
    lst = lst + [3]         # new list
    print(alias, lst)

    x = [1, 2, 3, 4]
    x[1:3] = [[2, 3], 4]
    print(x)

    acc = make_account(100)
    print(acc(30), acc(30), acc(100))

    print(selection_sort([3, -7, 1, -2], key=abs))
    data = sorted([42, 7, 19, 3, 88, 51])
    print(data, bin_search(data, 51), bin_search(data, 50))
    print((2018), (2018,), [1, 2] < [1, 3], "apple" < "banana")
