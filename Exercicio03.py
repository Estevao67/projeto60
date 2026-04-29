kmViagem = float(input("Insira a distância da viagem:"))
kmPorL = float(input("Insira o consumo km por litro:"))
Preço = float(input("Insira o preço da gasolina:"))

LitrosTotal = kmViagem / kmPorL
Custo = LitrosTotal * Preço

print(f"Seu carro gastou {LitrosTotal} Litros e o gasto em reais foi de {Custo} !")
