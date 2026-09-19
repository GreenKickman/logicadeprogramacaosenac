import os

os.system("cls")

numero1 = int(input("Digite um número: "))

numero2 = numero1 * 2
print(f"{numero1} × 2 = {numero2}")

numero3 = numero2 + 80
print(f"{numero2} + 80 = {numero3}")

numero4 = numero3 / 2
print(f"{numero3} ÷ 2 = {numero4}")

resultado = numero4 - numero1
print(f"{numero4} - {numero1} = {resultado}")

print(f"\n Resultado final: {resultado}")