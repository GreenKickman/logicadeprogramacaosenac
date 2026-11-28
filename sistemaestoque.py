import os
os.system("cls")

produtos = [{"codigo": 404, "nome": "Pc", "preco": 15000.00, "quantidade": 5, "categoria": "Eletrônicos"}, {"codigo": 205, "nome": "Mouse", "preco": 50.00, "quantidade": 10, "categoria": "Periféricos"}]


def mostrar_menu():
    print("\n=== MENU DE PRODUTOS ===")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Alterar preço")
    print("5 - Entrada de estoque")
    print("6 - Saída de estoque")
    print("0 - Sair")


def cadastrar_produto(produtos):
    codigo = int(input("Código: "))
    nome = input("Nome: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade: "))
    categoria = input("Categoria: ")

    produto = {"codigo": codigo, "nome": nome, "preco": preco, "quantidade": quantidade, "categoria": categoria}

    produtos.append(produto)
    print("Produto cadastrado!")


def listar_produtos(produtos):
    for produto in produtos:
        print("\nCódigo:", produto["codigo"])
        print("Nome:", produto["nome"])
        print("Preço:", produto["preco"])
        print("Quantidade:", produto["quantidade"])
        print("Categoria:", produto["categoria"])


def buscar_produto(produtos, codigo):
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
    return None


def alterar_preco(produtos):
    codigo = int(input("Código do produto: "))
    produto = buscar_produto(produtos, codigo)

    if produto is not None:
        produto["preco"] = float(input("Novo preço: "))
        print("Preço atualizado!")
    else:
        print("Produto não encontrado.")


def entrada_estoque(produtos):
    codigo = int(input("Código do produto: "))
    produto = buscar_produto(produtos, codigo)

    if produto is not None:
        print("Estoque atual:", produto["quantidade"])
        entrada = int(input("Quantidade de entrada: "))

        if entrada > 0:
            produto["quantidade"] += entrada
            print("Novo estoque:", produto["quantidade"])
        else:
            print("A quantidade deve ser positiva.")
    else:
        print("Produto não encontrado.")


def saida_estoque(produtos):
    codigo = int(input("Código do produto: "))
    produto = buscar_produto(produtos, codigo)

    if produto is not None:
        print("Estoque atual:", produto["quantidade"])
        saida = int(input("Quantidade de saída: "))

        if saida <= 0:
            print("A quantidade deve ser positiva.")
        elif saida > produto["quantidade"]:
            print("Estoque insuficiente.")
        else:
            produto["quantidade"] -= saida
            print("Novo estoque:", produto["quantidade"])
    else:
        print("Produto não encontrado.")


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_produto(produtos)
    elif opcao == "2":
        listar_produtos(produtos)
    elif opcao == "3":
        codigo = int(input("Código do produto: "))
        produto = buscar_produto(produtos, codigo)

        if produto is not None:
            print(produto)
        else:
            print("Produto não encontrado.")
    elif opcao == "4":
        alterar_preco(produtos)
    elif opcao == "5":
        entrada_estoque(produtos)
    elif opcao == "6":
        saida_estoque(produtos)
    elif opcao == "0":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida.")