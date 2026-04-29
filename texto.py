import json

tx = input("Escreva seu texto: ")

with open("texto.json", "w") as texto:
    txt = json.dump(tx,texto)

