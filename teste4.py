import os
os.system("cls")

quantidade = int(input("Quantos alunos estão cadastrados? "))

total_geral = 0

for aluno in range(1, quantidade + 1):
    print(f"\nAluno {aluno}")

    nota1 = float(input("Digite a nota do 1º trimestre: "))
    nota2 = float(input("Digite a nota do 2º trimestre: "))
    nota3 = float(input("Digite a nota do 3º trimestre: "))

    soma = nota1 + nota2 + nota3
    media = soma / 3

    total_geral = total_geral + soma

    print(f"Soma das notas do aluno: {soma}")
    print(f"Média: {media:.1f}")

    if media >= 7:
        print("Aprovado")
    else:
        print("Reprovado")

print(f"\nResultado final: {total_geral}")