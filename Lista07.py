numeros = [10, 5, 22, 8, 31, 4]
listapares = []
listaimpares = []
for pares in numeros:
    if pares % 2 == 0:
          listapares.append(pares)
          

print(listapares)


for impares in numeros:
     if impares % 2 != 0:
          listaimpares.append(impares)

print(listaimpares)