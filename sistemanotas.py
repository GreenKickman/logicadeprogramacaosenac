import os
os.system("cls")

Nota1 = float(input("Digite a sua primeira nota: "))
Nota2 = float(input("Digite a sua segunda nota: "))

media = (Nota1 + Nota2) / 2

print(f"Média: {media:.1f}")

if media >= 7:
    print("Aprovado")
else:
    print("Reprovado")