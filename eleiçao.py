import os
os.system("cls")

print("===== ELEIÇÃO =====")
print()
print("Informe seu voto:")

print("1 - Lula")
print("2 - Bolsonaro")
print("3 - Dieimes")
print("4 - Durlo")
print("5 - Beneton")
print("6 - Pinga-Pinga")
print("7 - Branco")
print("8 - Anular")

voto = int(input("Digite seu voto: "))

if voto >= 1 and voto <= 6:
    if voto == 1:
        candidato = "Lula"
    elif voto == 2:
        candidato = "Bolsonaro"
    elif voto == 3:
        candidato = "Dieimes"
    elif voto == 4:
        candidato = "Durlo"
    elif voto == 5:
        candidato = "Beneton"
    elif voto == 6:
        candidato = "Pinga-Pinga"

    print(f"Você votou em: {candidato}")
    confirma = input("Confirma seu voto? (S/N): ")

    if confirma.upper() == "S":
        print("Voto confirmado!")
    else:
        print("Voto cancelado.")

elif voto == 7:
    print("Seu voto é branco.")
    confirma = input("Confirma? (S/N): ")

    if confirma.upper() == "S":
        print("Voto em branco confirmado.")
    else:
        print("Voto cancelado.")

elif voto == 8:
    print("Você anulou o voto.")
    confirma = input("Confirma? (S/N): ")

    if confirma.upper() == "S":
        print("Voto anulado.")
    else:
        print("Voto cancelado.")

else:
    print("Voto inválido.")