import os

os.system("cls")

nomes = []
notas = []

quantidade = int(input("Quantidade de alunos: "))

for contador in range(quantidade):

    nome = input("Digite o nome do aluno: ")

    nota1 = float(input("Digite a 1ª nota: "))
    nota2 = float(input("Digite a 2ª nota: "))
    nota3 = float(input("Digite a 3ª nota: "))
    nota4 = float(input("Digite a 4ª nota: "))

    media = (nota1 + nota2 + nota3 + nota4) / 4

    nomes.append(nome)
    notas.append(media)

print()
print("===== RESULTADOS =====")

for indice in range(len(nomes)):

    print(f"-Nome: {nomes[indice]}")
    print(f"Média: {notas[indice]:.1f}")

    if notas[indice] >= 7:
        print("O aluno está aprovado")
    else:
        print("O aluno está reprovado")