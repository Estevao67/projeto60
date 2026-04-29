listadicionario = [
        {"nome": "Joao" , "nota": [10,7,5]},
        {"nome": "Pedro" , "nota": [10,5,7]},
        {"nome": "Lucas" , "nota": [10,7,10]}
        ]

def gerar_relatorio(lista):
    aprovados = []

    for i in lista:
       media = sum(i["nota"]) / len(i["nota"])
       if media >= 7:
           aprovados.append(i["nome"])
    return aprovados


print(gerar_relatorio(listadicionario))





