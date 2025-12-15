11. Cálculo do IMC
peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = peso / (altura ** 2)

if imc < 18:
    print("Abaixo do peso")
elif imc <= 25:
    print("Peso adequado")
else:
    print("Acima do peso")
