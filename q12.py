12. Calculadora simples
a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
op = input("Digite o operador (+, -, *, /): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("Operador inválido")