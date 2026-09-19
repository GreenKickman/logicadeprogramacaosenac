import os
os.system("cls")

contador = 1
total = 0

while contador <= 5:
    numero = int(input(f"Digite o {contador}º número: "))
    total = total + numero
    contador = contador + 1

print(f"Soma final: {total}")