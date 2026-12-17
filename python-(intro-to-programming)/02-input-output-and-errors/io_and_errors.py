"""print, f-strings, conversions and the errors you get when they go wrong."""

a = 3.14159
print("a is:", a)
print("a", "b", "c", sep="-", end="!\n")
print(f"[{a:.2f}] [{a:10.3f}] [{a:#<10.2f}] [{7:!<8d}] [{'hi':^6}]")
print('{:10.3f}'.format(a), '%10.3f' % a)

print('C:\name')      # \n is a newline here!
print(r'C:\name')     # raw string, printed as typed

print(int(3.7), int("42") + 1, float("2.5"), str(5) + "5")

# each of these raises, we catch them just to show the name
for bad in ['int("ICSD")', '"Hi " + 5', '17 / 0', 'undefined_name']:
    try:
        eval(bad)
    except Exception as e:
        print(f"{bad:<16} -> {type(e).__name__}")

n = 10
n += 5
n //= 4
print(n)   # 3

# input() always gives a string; uncomment to try it
# age = int(input("Age: "))
# print("Next year you'll be", age + 1)
