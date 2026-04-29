VelocidadeCarro = float(input("Insira a velocidade do carro:"))
valorMulta = (VelocidadeCarro - 80) * 7
if VelocidadeCarro > 80:
    print (f"Você foi multado em {valorMulta}$ reais!")
else :
  print (f"Boa viagem, dirija com segurança my friend!")
  