filmes = [
    {"titulo":"filme1", "genero":"genero1"},
    {"titulo":"filme2", "genero":"genero2"},
    {"titulo":"filme3", "genero":"genero3"},

]
for i in filmes:
    escolhafilme = input("Insira o titulo de um filme:")
    if escolhafilme == i["titulo"]:
        print(f"Filme disponível")
