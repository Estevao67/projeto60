import random
numero_secreto = random.randint(1, 10)
numero = 0
while numero_secreto != numero:
    numero = int(input("Insira um número:"))
    if numero > numero_secreto:
        print(f"É menor")
    elif numero < numero_secreto:
        print(f"É maior")

else:
    print(f"Acertou mizera")