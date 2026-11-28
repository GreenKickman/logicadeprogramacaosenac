import os

def main():
    os.system("cls")

    while True:
        print("\n=== CALCULADORA ===")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")

        operacao = input("\nEscolha uma operação: ")

        if operacao == "0":
            print("Programa encerrado!")
            break

        if operacao not in ["1", "2", "3", "4"]:
            print("Operação inválida!")
            continue

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Digite apenas números!")
            continue

        if operacao == "1":
            resultado = num1 + num2
        elif operacao == "2":
            resultado = num1 - num2
        elif operacao == "3":
            resultado = num1 * num2
        elif operacao == "4":
            if num2 == 0:
                print("Não é possível dividir por zero!")
                continue
            resultado = num1 / num2

        print("Resultado:", resultado)


main()