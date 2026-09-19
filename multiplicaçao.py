import os
os.system("cls")

while True:
    try:
        n = int(input("Digite um número: "))
        break
    except ValueError:
        print("Digite números, não letras")

c = 1

while c <= 10:
    r = n * c
    print(f"{n} x {c} = {r}")
    c = c + 1