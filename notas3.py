import os

os.system("cls")

nome = input("Digite o seu nome: ")

total = 0

for c in range(1, 4):
    nota = float(input(f"Digite a {c}ª nota: "))
    total = total + nota

media = total / 3

print(f"Aluno: {nome}")
print(f"Média: {media:.1f}")

if media >= 7.0 and total >= 7.0:
    print("Você está aprovado")
else:
    print("Você está reprovado")