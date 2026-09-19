import os
os.system("cls")

alunos =["Ana", "Bruno", "Carlos", "Daniel", "Eduardo", "Felipe", "Gustavo", "Heitor", "Igor", "João", "Kaique", "Lucas", "Maria", "Nicolas", "Otávio", "Pedro", "Queila", "Rafael", "Samuel", "Thiago", "Ulisses", "Vinícius", "William", "Xavier", "Yuri", "Zeca"]
busca = input("Digite o nome: ")
encontrado = False
for aluno in alunos:
 if aluno == busca:
     encontrado = True
if encontrado:
 print("Aluno encontrado.")
else:
 print("Aluno não encontrado.")