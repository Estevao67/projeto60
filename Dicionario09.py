pratosprecos = {
    "macarrao":10,
    "hamburguer":20,
    "sushi":30
}
while True:
    print(f"1 - Ver cardápio completo")
    print(f"2 - Consultar preço de prato específico")
    print(f"3 - Para sair, digite 'sair'")
    opcao = (input("Escolha uma opção:"))
    if opcao == "1":
        for i, item in pratosprecos.items():
            print(i,item)
    elif opcao == "2":
        consultaprato = input("Valor de qual prato deseja consultar:")
        print(pratosprecos[consultaprato])
    elif opcao == "sair":
        break