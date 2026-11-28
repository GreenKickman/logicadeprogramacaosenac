import os
os.system("cls")

produtos = [
    {"codigo": 404, "nome": "Pc", "preco": 15000.00, "quantidade": 5, "categoria": "Eletrônicos"},
    {"codigo": 205, "nome": "Mouse", "preco": 50.00, "quantidade": 10, "categoria": "Periféricos"}]

def buscar_produto(produtos, codigo):
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
    return None

def mostrar_produto(produto):
    print("Código:", produto["codigo"])
    print("Nome:", produto["nome"])
    print("Preço:", produto["preco"])
    print("Quantidade:", produto["quantidade"])
    print("Categoria:", produto["categoria"])

codigo = int(input("Digite o código do produto: "))

resultado = buscar_produto(produtos, codigo)

if resultado is not None:
    mostrar_produto(resultado)
else:
    print("Produto não encontrado.")