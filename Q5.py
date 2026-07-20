def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c

x = int(input("Enter 1st no.: "))
y = int(input("Enter 2nd no.: "))
z = int(input("Enter 3rd no.: "))

print("Greatest Number =", greatest(x, y, z))
