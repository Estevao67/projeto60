usuarios_cadastrados = []
senhas_cadastradas = []
while True:
    print(f"1 - Cadastrar novo usuário")
    print(f"2 - Fazer login")
    print(f"3 - Sair")
    numero = int(input("Insira uma opção:"))
    if numero == 1:
        nome = input("Insira nome de usuário:")
        if nome in usuarios_cadastrados:
            print(f"Usuário já cadastrado.")
        else:
            usuarios_cadastrados.append(nome)
            senha = int(input("Insira senha numérica:"))
            senhas_cadastradas.append(senha)
            print(f"Usuário cadastrado!")
    elif numero == 2:
        usuário = input("Insira o usuário:")
        senhalogin = int(input("Insira a senha:"))
        if usuário in usuarios_cadastrados and senhalogin in senhas_cadastradas:
            print(f"Bem vindo!")
        else:
            print(f"Acesso Negado.")
    elif numero == 3:
        break
    else:
        print("Escolha novamente.")
        
