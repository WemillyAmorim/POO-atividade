8. Número do meio
a = int(input("Número 1: "))
b = int(input("Número 2: "))
c = int(input("Número 3: "))

if (a > b and a < c) or (a > c and a < b):
    print("Número do meio:", a)
elif (b > a and b < c) or (b > c and b < a):
    print("Número do meio:", b)
else:
    print("Número do meio:", c)
