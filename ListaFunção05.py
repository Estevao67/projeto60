a = []
def lN(a):
    return sum(a) / len(a)

for i in range(3):
    media = (float(input("Insira 03 notas: ")))
    a.append(media)


print(lN(a))
