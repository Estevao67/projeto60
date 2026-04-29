while True:
    print("1 - Criar Conta")
    print("2 - Realizar Login")

    op = input("Escolha uma opção: ")
    if op == "1":
        import json
        with open("usuarios.json", "r") as usuario:
            r = json.load(usuario)
        nome = input("Digite seu nome:")
        senha = input("Digite uma senha numérica:")
        id += 1
        novoUsuario = [{
            "nome": nome,
            "senha": senha,
            "id": id
        }]
        r.append(novoUsuario)
        
        with open("usuarios.json", "w") as write:
            json.dump(r,write)
        
    
        