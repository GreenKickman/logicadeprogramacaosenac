import os
os.system("cls")

matriz = []
for i in range(2):
    linha = []
    for j in range(3):
        valor = int(input(f"Valor [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)


for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()