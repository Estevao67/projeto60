categorias = {
    "Eletrônicos": 1005,
    "Roupas": 105 ,
    "Alimentos": 15
}

for objeto, valor in categorias.items():
    print(f"Categoria: {objeto} - Total: R$ {valor}")