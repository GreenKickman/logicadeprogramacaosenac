import os
os.system("cls")

media = float(input("Digite a média: "))
frequencia = int(input("Digite a frequência: "))

if media >= 7 and frequencia >= 75:
    print("Aprovado")
else:
    print("Reprovado")