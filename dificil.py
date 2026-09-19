import os
os.system("cls")

opcao = 0

while opcao != 4:
    print("------- Menu -------")
    print("1 - Somar dois números")
    print("2 - Verificar se um número é par ou ímpar")

    print("3 - Mostrar uma mensagem de boas-vindas")
    print("4 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))
            soma = numero1 + numero2
            print(f"---Soma: {soma}---")

        elif opcao == 2:
            numero = int(input("Digite um número: "))

            if numero % 2 == 0:
                print("---O número é par---")
            else:
                print("---O número é ímpar---")

        elif opcao == 3:
            print("---Seja muito bem -vindo---")

        elif opcao == 4:
            print("---Encerrando o programa---")

        else:
            print("---Opção inválida---")

    except ValueError:
        print("---Digite números---")