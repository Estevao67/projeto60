carrinho = []
soma = 0
while True: 
    print ("1 - Adicionar Item")
    print ("2 - Remover Item")
    print ("3 - Fechar Conta")
    print ("4 - Sair")
    op = input("Digite uma opção:")

    if op == "1":
        nome = input("Digite o nome do item:")
        preço = (float(input("Digite o preço do item:")))
        item = {
            "nome":nome,
            "preço":preço
        }
        carrinho.append(item)
    if op == "2":
        for indice, valor in enumerate(carrinho):
            print(f" Item {indice + 1} - {valor}")
        remover = (int(input("Selecione o número do item que deseja remover: ")))
        if remover >= 1 and remover <= len(carrinho):
            carrinho.pop(remover - 1)
    if op == "3":
        for i in carrinho:
            soma += i["preço"]
        print(f"Total a pagar:{soma}")

    if op == "4":
        break
    
