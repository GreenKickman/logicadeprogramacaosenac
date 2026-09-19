import os

os.system("cls")

nomes = []

quantidade = int(input("Quantos alunos tem na sala? "))

for contador in range(quantidade):
    nome = input("Digite o nome de um aluno: ")
    nomes.append(nome)

print(nomes)