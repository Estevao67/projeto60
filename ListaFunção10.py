def percorrer():
            opp = input("Digite a categoria:")
            for i in sistema:
                if opp == i["Categoria"]:
                    return sum(i["Valor"])

sistema = [
    {"Categoria": "Lazer", "Valor": [100,200,300]},
    {"Categoria": "Alimentação", "Valor": [300,200,100]}
]
while True:
    print("1 - Registrar Gasto")
    print("2 - Extrato Geral")
    print("3 - Ver Total por Categoria")
    print("4 - Sair")

    op = input("Escolha uma opção: ")

    if op == "1":
        for i in sistema:
            print(i["Categoria"])
        opp = input("Selecione uma categoria:")
        for x in sistema:
            if opp == x["Categoria"]:
                oppp = (int(input("Informe o valor gasto:")))
                x["Valor"].append(oppp)
        print(sistema)

    if op == "2":
        print(sistema)

    if op == "3":

        print(percorrer())

    if op == "4":
        print("Off!")
        break
                    
