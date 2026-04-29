itensDisponiveis = [{"Pizza": 40 },{"Hamburguer": 25} , {"Refrigerante": 8}]

meuPedido = []

while True:
    print("1 - Ver Cardápio")
    print("2 - Adicionar ao Pedido")
    print("3 - Finalizar Conta")
    print("4 - Sair")
    op = input("Digite uma opção: ")
    if op == "1":
        print(itensDisponiveis)

    elif op == "2":
        print(itensDisponiveis)
        pedido = input("Digite qual o seu pedido:")
        for x in itensDisponiveis:
            if pedido in x:
                meuPedido.append(x)
                print("Item adicionado!")
    
    elif op == "3":
        def calcular_total(y):
            total = 0
            for item in y:
                for valor in item.values():
                    total += valor
            return total + 5
        print(f"Total: {calcular_total(meuPedido)}")
    
    elif op == "4":
        print("Off!")
        break
