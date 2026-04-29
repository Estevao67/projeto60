listaprodutos = []

contador = 0
id = 0
while True:
    print(f"1 - Adicionar Produto")
    print(f"2 - Consultar por ID")
    print(f"3 - Relatório Geral")
    print(f"4 - Sair")
    
    op = input("Digite uma opção:")

    if op == "1":
        nome = input("Digite o nome do produto:")
        preco = (float(input("Digite o preço do produto:")))
        contador += 1
        id = contador + 1
        produto = {
    "id": id,
    "nome": nome,
    "preço": preco
}
        listaprodutos.append(produto)
        
    if op == "2":
        for i in listaprodutos:
            print(i["id"])

        op = int(input("Digite o numero de ID que você quer consultar:  "))
        for i in listaprodutos:
            if i["id"] == op:
                print(f"{i["id"]} - {i["nome"]}: R${i["preço"]}")


    if op == "3":
        for indice, valor in enumerate(listaprodutos):
            print(f"Produto: {indice} - {valor}")
    
    if op == "4":
        break