import os

os.system("cls")

nomes = ["Gustavo", "Pedro", "Cláudio", "Felipe", "Ana", "Heitor"]
notas = []

for nome in nomes:
    nota = float(input(f"Digite a nota de {nome}: "))
    notas.append(nota)

maior = max(notas)
menor = min(notas)

print()
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")