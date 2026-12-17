"""Grade averages, word counts, a tiny stock system and set operations."""


def averages(grades):
    """{name: [grades]} -> {name: average}"""
    return {name: sum(g) / len(g) for name, g in grades.items() if g}


def word_count(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def add_stock(stock, item, qty):
    stock[item] = stock.get(item, 0) + qty


def sell(stock, item, qty):
    if stock.get(item, 0) < qty:
        return False
    stock[item] -= qty
    if stock[item] == 0:
        del stock[item]
    return True


if __name__ == "__main__":
    print(averages({"ann": [8, 9, 10], "bob": [5, 6], "cid": []}))
    print(word_count("the cat saw the other cat"))

    stock = {}
    add_stock(stock, "pen", 3)
    print(sell(stock, "pen", 2), sell(stock, "pen", 5), stock)

    for k, v in {"x": 1, "y": 2}.items():
        print(k, v)

    a, b = {1, 2, 3}, {2, 3, 4}
    print(a & b, a | b, a - b, a ^ b)
    print(len(set(["ann", "bob"] + ["bob", "cid"])))
    print(type({}), type(set()))
