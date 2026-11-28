import os
os.system("cls")

numeros = [10, 25, 3, 18, 40]
procurado = 18
for i in range(len(numeros)):
 if numeros[i] == procurado:
     print(f"Encontrado na posição {i}") 
     break