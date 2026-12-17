"""math, random and statistics with the usual exercises."""
import math
import random
import statistics
from math import sqrt


def distance(x1, y1, x2, y2):
    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def triangle_sides(hypotenuse, angle_deg):
    a = math.radians(angle_deg)
    return hypotenuse * math.sin(a), hypotenuse * math.cos(a)


def make_teams(people, size):
    people = people[:]          # copy, shuffle changes the list itself
    random.shuffle(people)
    return [people[i:i + size] for i in range(0, len(people), size)]


def guessing_game(guesses, secret):
    """Plays with a list of guesses so it runs without input()."""
    for tries, g in enumerate(guesses, start=1):
        if g == secret:
            return f"found {secret} in {tries} tries"
        hint = "close" if abs(g - secret) <= 5 else "far"
        print(f"{g}: {'higher' if g < secret else 'lower'} ({hint})")
    return "out of guesses"


if __name__ == "__main__":
    random.seed(1)
    print(distance(0, 0, 3, 4), math.pow(2, 3), 2 ** 3, math.floor(-2.5), math.ceil(2.1))
    print([round(s, 2) for s in triangle_sides(10, 30)])
    print(make_teams(["a", "b", "c", "d", "e", "f"], 2))
    secret = random.randint(1, 100)
    print(guessing_game([50, 25, 12, secret], secret))
    print(statistics.mean([1, 2, 3, 4]), statistics.median([1, 2, 3, 4]))
