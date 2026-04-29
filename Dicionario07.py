frutas = {
    "maça":10,
    "banana":20,
    "pera":0
}
print(frutas)
escolhefruta = input("Qual fruta você escolhe?")
if escolhefruta in frutas:
    frutas[escolhefruta] -= 1
    print(frutas)
else:
    print(f"Item esgotado.")