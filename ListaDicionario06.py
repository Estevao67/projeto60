listatarefa = []
while True:
    print(f"1 - Adicionar Tarefa:")
    print(f"2 - Visualizar Lista:")
    print(f"3 - Concluir Tarefa:")

    escolha = input("Entre uma opção:")
    if escolha == "1":
        nometarefa = input("Nome da tarefa:")
        descricaotarefa = input("Descrição da tarefa:")
        tarefa = {"nome":nometarefa, "descrição":descricaotarefa, "status":"pendente"}
        listatarefa.append(tarefa)
    if escolha == "2":
        print(listatarefa)
    if escolha == "3":
        concluido = input("Qual tarefa deseja concluir:")
        for i in listatarefa:
            if concluido == i['nome']:
                i["status"] = "Concluido"

                



