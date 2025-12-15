9. Situação do aluno
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))

media = (n1 + n2 + n3 + n4) / 4

if media >= 7:
    print("Aprovado por média")
elif media >= 4:
    print("Prova final")
    nota_final = 10 - media
    print("Precisa tirar", nota_final, "na prova final")
else:
    print("Reprovado por média")
