import os
os.system("cls")

numeros = [16, 3, 8, 6, 34, 7, 9, 30, 103, 434, 0]
for i in range(len(numeros)):
 for j in range(len(numeros) - 1):
    if numeros[j] > numeros[j + 1]:
     numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
print(numeros)
