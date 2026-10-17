a = int(input("Enter a number a: "))
b = int(input("Enter a number b: "))
c = int(input("Enter a number c: "))

if a>=b and a>=c:
    print(a, "is the largest")
elif b>=a and b>=c:
    print(b, "is the lergest")
else:
    print(c, "is the largest")