import random
import os

opcoes = ["pedra 🪨", "papel 📄", "tesoura ✂️"]

while True:
    os.system("cls")  # No Linux/macOS use "clear"

    print("=== PEDRA, PAPEL OU TESOURA ===")
    print("1 - Pedra 🪨")
    print("2 - Papel 📄")
    print("3 - Tesoura ✂️")
    print("0 - Sair 🚪")

    escolha = input("\nEscolha uma opção: ")

    if escolha == "0":
        print("Até a próxima!👋")
        break

    if escolha == "1":
        jogador = "pedra 🪨"
    elif escolha == "2":
        jogador = "papel 📄"
    elif escolha == "3":
        jogador = "tesoura ✂️"
    else:
        print("Opção inválida!")
        input("\nPressione Enter para continuar...")
        continue

    computador = random.choice(opcoes)

    print(f"\nVocê escolheu: {jogador}")
    print(f"Computador escolheu: {computador}")

    if jogador == computador:
        print("\n Empate!")
    elif (
        (jogador == "pedra 🪨" and computador == "tesoura ✂️") or
        (jogador == "papel 📄" and computador == "pedra 🪨") or
        (jogador == "tesoura ✂️" and computador == "papel 📄")
    ):
        print("\n Você venceu!")
    else:
        print("\n Você perdeu!")

    input("\nPressione Enter para jogar novamente...")