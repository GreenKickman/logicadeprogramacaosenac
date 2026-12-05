import os
os.system("cls")

produtos = [
 {"codigo": 10, "nome": "Mouse"},
 {"codigo": 20, "nome": "Teclado"},
 {"codigo": 30, "nome": "Monitor"}
]
indice = {}
for produto in produtos:
 indice[produto["codigo"]] = produto