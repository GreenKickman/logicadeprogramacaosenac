import os
os.system("cls")

dinheiro = float(input("Quanto dinheiro você tem? R$ "))

if dinheiro < 3:
    print("Mendigo")
elif dinheiro < 10:
    print("Dá para comprar uma bala")
elif dinheiro < 100:
    print("Dá para comprar uma cesta básica")
elif dinheiro < 1000:
    print("Dá para fazer a compra do mês")
elif dinheiro < 10000:
    print("Dá para comprar um cachorro")
else:
    print("Dá para comprar bastante coisa")