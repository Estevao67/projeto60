agenda = []
while True:
    
    nome1 = input("Insira o primeiro nome:")
    telefone1 = (int(input("Insira o primeiro telefone:")))
    contato1 = {"nome1":nome1 , "telefone1":telefone1}
    agenda.append(contato1)

    nome2 = input("Insira o segundo nome:")
    telefone2 = (int(input("Insira o segundo telefone:")))
    contato2 = {"nome2":nome2 , "telefone2":telefone2}
    agenda.append(contato2)

    nome3 = input("Insira o terceiro nome:")
    telefone3 = (int(input("Insira o terceiro telefone:")))
    contato3 = {"nome3":nome3 , "telefone3": telefone3}
    agenda.append(contato3)
    break

print(agenda)



    