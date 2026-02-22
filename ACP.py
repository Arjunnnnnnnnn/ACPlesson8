a = int(input("Enter number: "))
b = int(input("Enter number: "))
c = int(input("Enter number: "))
print(f"Before: a={a}, b={b}, c={c}")
a, b, c = b, c, a
print(f"After:  a={a}, b={b}, c={c}")