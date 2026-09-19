import os

os.system("cls")

nome = input("Digite o nome do aluno: ")

def pedir_nota(numero):
    while True:
        nota = float(input(f"Digite a nota do {numero}º bimestre (0 a 100): "))

        if nota >= 0 and nota <= 100:
            return nota
        else:
            print("Nota inválida, digite um valor entre 0 e 100.")

bimestre1 = pedir_nota(1)
bimestre2 = pedir_nota(2)
bimestre3 = pedir_nota(3)
bimestre4 = pedir_nota(4)

media = (bimestre1 + bimestre2 + bimestre3 + bimestre4) / 4

print("\n===== BOLETIM =====")
print(f"Aluno: {nome}")
print(f"Média final: {media:.1f}")

if media >= 70:
    print("Aprovado")
else:
    print("Reprovado")