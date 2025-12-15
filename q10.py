10. Número por extenso (1 a 10)
num = int(input("Digite um número entre 1 e 10: "))

extenso = {
    1: "um", 2: "dois", 3: "três", 4: "quatro", 5: "cinco",
    6: "seis", 7: "sete", 8: "oito", 9: "nove", 10: "dez"
}

print(extenso.get(num, "Número inválido"))
