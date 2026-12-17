"""Write a file of temperatures, read it back, write a summary file.

Uses a temporary folder so it doesn't leave files around.
"""
import os
import tempfile

folder = tempfile.mkdtemp()
data = os.path.join(folder, "temps.txt")
summary = os.path.join(folder, "summary.txt")

with open(data, "w", encoding="utf-8") as f:
    f.write("2026-12-01 12.5\n")
    f.write("2026-12-02 -1.0\n")
    print("2026-12-03 15.25", file=f)        # print adds the newline

with open(data, "a", encoding="utf-8") as f:  # 'a' keeps what's there
    f.write("2026-12-04 9.0\n")

temps = []
with open(data, encoding="utf-8") as f:
    for line in f:
        date, value = line.strip().split()
        temps.append((date, float(value)))

best_date, best = max(temps, key=lambda t: t[1])
avg = sum(v for _, v in temps) / len(temps)
negatives = sum(1 for _, v in temps if v < 0)

with open(summary, "w", encoding="utf-8") as out:
    print(f"days: {len(temps)}", file=out)
    print(f"average: {avg:.2f}", file=out)
    print(f"max: {best} on {best_date}", file=out)
    print(f"negative days: {negatives}", file=out)

with open(summary, encoding="utf-8") as f:
    print(f.read(), end="")
    f.seek(0)
    print(repr(f.readline()))
    f.read()
    print(repr(f.readline()))                 # '' means end of file
