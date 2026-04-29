import json

with open ("texto.json", "r") as read:
    r = json.load(read)


print(r)