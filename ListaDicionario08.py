clima = [

]

while True:
    print("1 - Registrar Dia")
    print("2 - Relatório de Variação")
    print("3 - Sair")
    op = input("Digite uma opção:")
    if op == "1":
        dia1 = (int(input("Registre o dia:")))
        temperaturaMais = (float(input("Registre a temperatura máxima:")))
        temperaturaMenos = (float(input("Registre a temperatura mínima:")))                
        dia = {
            "dia":dia1,
            "temperatura+":temperaturaMais,
            "temperatura-":temperaturaMenos
        }
        clima.append(dia)

    elif op == "2":
        for i in clima:
           variacao =  i["temperatura+"] - i["temperatura-"]
           print(variacao)
    elif op == "3":
        break