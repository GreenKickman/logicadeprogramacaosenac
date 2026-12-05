import os
os.system("cls")

import csv
alunos = [
 {"nome": "Ana", "idade": 17, "media": 8.5},
 {"nome": "Bruno", "idade": 18, "media": 7.0}
]

with open("alunos.csv", "w", newline="", encoding="utf-8") as arquivo:
    campos = ["nome", "idade", "media"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos)

    escritor.writeheader()
    escritor.writerows(alunos)
