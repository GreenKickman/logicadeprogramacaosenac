
import os
os.system("cls")

produto = {"codigo": 404, "nome": "Pc", "preço": 15000, "quantidade": 150, "categoria": "Eletrônicos"}

print("Produto:")
print(produto)

produto["quantidade"] += 10
produto["preço"] = 15500
produto["ativo"] = True

print("\nProduto:")
print(produto)
