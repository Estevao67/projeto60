soma = 0
while True:
    numero = float(input("Valor:"))
    if numero == 0:
        break
    soma += numero
print(f"Total:{soma}")