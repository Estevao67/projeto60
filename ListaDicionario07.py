listaranking = []
while True:
    print("1 - Registrar Record")
    print("2 - Ver Líder")
    print("3 - Visualizar Todos")
    print("4 - Sair")
    op = input("Digite uma opção:")

    if op == "1":
        nome = input("Nickname:")
        pontuacao = (float(input("Insira pontuação:")))
        record1 = {"nome":nome , "pontuação":pontuacao}
        listaranking.append(record1)
    elif op == "2":
        lider = listaranking[0]
        for i in listaranking:
            if i["pontuação"] > lider["pontuação"]:
                lider = i
        print(f"{lider}")
    elif op == "3":
        for indice, valor in enumerate(listaranking):
            print(f"{valor["nome"]}")
    elif op == "4":
        break
    
                 