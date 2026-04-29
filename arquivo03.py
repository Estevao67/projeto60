import json

new = input("Digite novo texto:")

with open("texto.json" , "w") as write:
    json.dump(new,write)

