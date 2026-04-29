produtos = [{
    "nome": "Computador",
    "preco": 5000,
    "quantidade": 5,
}]

for estoque in produtos:
    total =  estoque['preco'] * estoque['quantidade']
    print(total)
