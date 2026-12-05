import os

def limpar_tela():
    os.system("cls")


def pausar():
    input("\nPressione ENTER para continuar...")


def main():
    while True:
        limpar_tela()

        print("=== SISTEMA DE CADASTRO ===")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            print("\nCadastrando...")
            pausar()

        elif opcao == "2":
            print("\nListando...")
            pausar()

        elif opcao == "0":
            print("\nPrograma encerrado!")
            break

        else:
            print("\nOpção inválida!")
            pausar()


main()