
import os
os.system("cls")

produtos = [
    {"codigo": 404, "nome": "Pc", "preco": 1500, "quantidade": 5, "categoria": "Eletrônicos"},
    {"codigo": 405, "nome": "Bife", "preco": 150, "quantidade": 10, "categoria": "Alimentos"},
    {"codigo": 406, "nome": "Sofá", "preco": 1300, "quantidade": 7, "categoria": "Móveis"}]

print("======Entrada de Estoque======")

codigo = int(input("Digite o código do produto: "))
encontrado = False

for produto in produtos:
    if produto["codigo"] == codigo:
        encontrado = True
        print("Estoque atual:", produto["quantidade"])
        adicao = int(input("Digite um novo acréscimo no estoque: "))
        produto["quantidade"] += adicao
        print("Novo estoque:", produto["quantidade"])
        break

if encontrado == False:
    print("Produto não encontrado.")
