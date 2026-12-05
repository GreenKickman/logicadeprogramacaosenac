import os
os.system("cls")

arquivo = open("mensagem.txt", "w", encoding="utf-8")
arquivo.write("Olá, turma!\n")
arquivo.write("Estamos salvando dados.\n")
arquivo.close()