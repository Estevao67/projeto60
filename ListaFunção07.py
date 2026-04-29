listadeprodutos = [{
        "nome": "Abacaxi"
    },
    {
        "nome": "Uva"
    },
    {
        "nome": "Melão"
    }
    ]
nome = input("Digite um nome de produto:")

def buscar_produto(a,b):
    for x,y in enumerate(a):
        if b == y["nome"]:
            return listadeprodutos[x]


print(buscar_produto(listadeprodutos, nome))

 