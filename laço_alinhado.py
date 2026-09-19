import os

os.system("cls")

alunos = int(input("Quantos alunos existem na turma? "))

while alunos <= 0:
    print("Quantidade inválida.")
    alunos = int(input("Digite novamente: "))

soma = 0

for contador in range(alunos):

    nota = float(input("Digite a nota: "))

    while nota < 0 or nota > 10:
        print("Nota inválida.")
        nota = float(input("Digite novamente: "))

    soma = soma + nota

media = soma / alunos

print(f"Média da turma: {media:.1f}")