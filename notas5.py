import os
os.system("cls")

notas = []

quantidade = int(input("Quantidade de notas: "))

for contador in range(quantidade):
    nota = float(input(f"Digite a {contador + 1}ª nota: "))
    notas.append(nota)

print()
print("Notas:")
print(notas)

soma = 0

for nota in notas:
    soma = soma + nota

media = soma / len(notas)

maior = max(notas)
menor = min(notas)

acima_da_media = 0

for nota in notas:
    if nota > media:
        acima_da_media = acima_da_media + 1

print(f"Média: {media:.2f}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
print(f"Notas acima da média: {acima_da_media}")