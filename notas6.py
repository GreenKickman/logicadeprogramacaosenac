import os
os.system("cls")

notas = [8, 6, 9, 7, 5]
aprovados = 0
for nota in notas:
 if nota >= 7:
    aprovados = aprovados + 1
print(f"Aprovados: {aprovados}")