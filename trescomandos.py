import os
os.system("cls")

bateria = int(input("Digite a bateria: "))

if bateria >= 50:
    print("Bateria: Boa")
elif bateria >= 23:
    print("Bateria: Merdiana")
else:
    print("Bateria: Ruim")


qualidade = int(input("Digite a qualidade do atendimento: "))

if qualidade >= 8:
    print("Atendimento excelente")
elif qualidade >= 5:
    print("Atendimento bom")
else:
    print("Atendimento HORRÍVEL")


idade = int(input("Digite sua idade: "))

if idade < 18:
    print("Menor de idade")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")

        