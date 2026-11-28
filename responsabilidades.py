import os
os.system("cls")

def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def definir_situacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

def mostrar_resultado(nome, media, situacao):
    print("\nNome:", nome)
    print("Média:", round(media, 2))
    print("Situação:", situacao)

nome = input("Nome do aluno: ")

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = calcular_media(n1, n2, n3)
situacao = definir_situacao(media)
mostrar_resultado(nome, media, situacao)