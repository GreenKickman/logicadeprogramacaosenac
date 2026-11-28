import os
os.system("cls")

import random
secreto = random.randint(1, 5)
palpite = int(input("Adivinhe um número de 1 a 5: "))
if palpite == secreto:
 print("Você acertou!")
else:
 print(f"O número era {secreto}.")
