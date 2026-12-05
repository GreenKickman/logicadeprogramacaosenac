import os
os.system("cls")

with open("mensagem.txt", "r", encoding="utf-8") as arquivo:
 for linha in arquivo:
    print(linha.strip())
