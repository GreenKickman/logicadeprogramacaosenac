import os
os.system("cls")


produtos = ["Cebolinha", "Computador", "Iphone", "Bizarro", "Privada", "Pão", "Pedro", "Gustavo", "Papagaio", "Pimenta", "Lancheira"]

produto = input("Digite o nome do produto: ")

encontrado = False

for indice in range(len(produtos)):
    if produtos[indice].lower() == produto.lower():
        encontrado = True
        print(f"Produto encontrado no estoque do Mercado Desconfiança!")
        print(f"Índice: {indice}")

if encontrado == False:
    print("Produto não encontrado no estoque do Mercado Desconfiança.")