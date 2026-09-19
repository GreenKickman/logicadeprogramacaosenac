import random
import os

numero_secreto = random.randint(1, 100)
tentativas = 10

while tentativas > 0:
    os.system("cls")  # No Linux/macOS use "clear"

    print("===  JOGO: ADIVINHE O NÚMERO ===")
    print(f"Tentativas restantes: {tentativas}")

    try:
        palpite = int(input("Digite um número de 1 a 100: "))

        if palpite < 1 or palpite > 100:
            print("\n Digite um número entre 1 e 100!")
            input("\nPressione Enter para continuar...")
            continue

        if palpite == numero_secreto:
            print(f"\n Parabéns! Você acertou o número {numero_secreto}!")
            break

        tentativas -= 1

        if tentativas > 0:
            if palpite < numero_secreto:
                print("\n O número secreto é MAIOR.")
            else:
                print("\n O número secreto é MENOR.")

            input("\nPressione Enter para continuar...")
        else:
            print(f"\n Você perdeu HAHAHAHAHAHAHAHAHA! O número era {numero_secreto}.")

    except ValueError:
        print("\n Digite apenas números!")
        input("\nPressione Enter para continuar...")