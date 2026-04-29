soma = 0
contador = 0
total = 0
disciplinas = {
    "materia": "matemática",
    "p1": 8,
    "p2": 7,
    "p3":10
}

for i in disciplinas.values():
    if i != disciplinas["materia"]:
        soma = soma + i
        contador +=1
total = soma / contador
print(total)