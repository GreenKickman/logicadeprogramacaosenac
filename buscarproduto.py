import os
os.system("cls")

produtos = [{"codigo": 404, "nome": "Pc", "preco": 150.00, "quantidade": 150, "categoria": "Eletrônicos"},
            {"codigo": 405, "nome": "Maçã", "preco": 5.00, "quantidade": 180, "categoria": "Alimentos"},
            {"codigo": 406, "nome": "Frango", "preco": 110.00, "quantidade": 20, "categoria": "Congelados"},
            {"codigo": 407, "nome": "Cadeira", "preco": 150.00, "quantidade": 20, "categoria": "Móveis"}]

codigo = int(input("Digite o código do produto: "))

encontrado = False

for produto in produtos:
    if produto["codigo"] == codigo:
        valor_estoque = produto["preco"] * produto["quantidade"]

        print("Nome:", produto["nome"])
        print("Preço: R$", produto["preco"])
        print("Quantidade:", produto["quantidade"])
        print("Valor total em estoque: ", valor_estoque)

        encontrado = True
        break
if encontrado == False:
    print("O produto não foi encontrado.")