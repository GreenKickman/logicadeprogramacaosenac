import os

os.system("cls")

nome = input("Digite o nome da pessoa: ")

produto1 = input("Digite o nome do 1º produto: ")
valor1 = float(input("Digite o valor do 1º produto: R$ "))

produto2 = input("Digite o nome do 2º produto: ")
valor2 = float(input("Digite o valor do 2º produto: R$ "))

produto3 = input("Digite o nome do 3º produto: ")
valor3 = float(input("Digite o valor do 3º produto: R$ "))

total = valor1 + valor2 + valor3

desconto = total * 0.10
total_com_desconto = total - desconto

print("\n===== COMPRA =====")
print(f"Cliente: {nome}")
print(f"{produto1}: R$ {valor1:.2f}")
print(f"{produto2}: R$ {valor2:.2f}")
print(f"{produto3}: R$ {valor3:.2f}")
print("-" * 25)
print(f"Subtotal: R$ {total:.2f}")
print(f"Desconto 10%: R$ {desconto:.2f}")
print(f"TOTAL A PAGAR: R$ {total_com_desconto:.2f}")