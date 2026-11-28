import os

os.system("cls")

numeros = []

for contador in range(10):
    numero = int(input(f"Digite o {contador + 1}º número: "))
    numeros.append([numero, contador + 1])

for i in range(len(numeros)):
    for j in range(len(numeros) - 1):
        if numeros[j][0] > numeros[j + 1][0]:
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

procurado = int(input("Digite o valor que deseja procurar: "))

inicio = 0
fim = len(numeros) - 1
encontrado = False

while inicio <= fim:
    meio = (inicio + fim) // 2

    if numeros[meio][0] == procurado:
        encontrado = True
        print(f"Valor encontrado na posição {numeros[meio][1]}, encerrando programa...")
        break

    elif procurado < numeros[meio][0]:
        fim = meio - 1

    else:
        inicio = meio + 1

if not encontrado:
    print("Valor não encontrado, encerrando programa...")