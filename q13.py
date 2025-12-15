mes = int(input("Digite um número de 1 a 12 correspondente ao mês: "))

if mes >= 1 and mes <= 3:
    print("1º Trimestre")
elif mes >= 4 and mes <= 6:
    print("2º Trimestre")
elif mes >= 7 and mes <= 9:
    print("3º Trimestre")
elif mes >= 10 and mes <= 12:
    print("4º Trimestre")
else:
    print("Mês inválido")