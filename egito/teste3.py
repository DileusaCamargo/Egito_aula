soma = 0
for i in range(1, 4):
    nota = float(input(f"Nota {i} (0 a 10): "))
while nota < 0 or nota > 10:
    print("Nota inválida!")
nota = float(input(f"Nota {i} (0 a 10): "))
soma += nota
media = soma / 3
total_aulas = int(input("Total de aulas: "))
faltas = int(input("Número de faltas: "))
limite = 0.25 * total_aulas
if faltas > limite:
    situacao = "Reprovado por falta"
elif media < 4:
    situacao = "Reprovado por nota"
elif media < 6:
    situacao = "Recuperação"
else:
    situacao = "Aprovado"
print("Situação final:", situacao)