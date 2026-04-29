usuarios = {
        "joao":123
}

usuario1 = input("Digite usuário:")
senha = int(input("Digite senha:"))

if usuario1 in usuarios and senha == usuarios["joao"]:
    print(f"Bem vindo!")
else:
    print(f"Acesso negado.")