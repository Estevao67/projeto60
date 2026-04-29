id = 0
import json
while True:
    print("1 - Criar Conta")
    print("2 - Realizar Login")

    op = input("Escolha uma opção: ")
    if op == "1":
        import json
        with open("usuarios.json", "r", encoding="utf-8") as usuario:
            r = json.load(usuario)
        nome = input("Digite seu nome:")
        senha = input("Digite uma senha numérica:")
        novoUsuario = {
            "nome": nome,
            "senha": senha,
            "id": len(r) +1
        }
        
        r.append(novoUsuario)


        with open("usuarios.json", "w", encoding="utf-8") as write:
            json.dump(r,write)

    elif op == "2":
        with open("usuarios.json", "r", encoding="utf-8") as usuario:
            r = json.load(usuario)
            digitoNome = input("Insira nome:")
            digitoSenha = input("Insira senha:")
            for i in r:
                if i["nome"] == digitoNome and i["senha"] ==  digitoSenha:
                    print("1 - Cadastrar Produtos")
                    print("2 - Listar Produtos")
                    print("3 - Remover Produtos")
                op = input("Digite uma opção:")
                
                if op == "1":
                    with open("produtos.json","r", encoding="utf-8") as p:
                        produto1 = json.load(p)
                        
                    nome = input("Digite o nome do produto:")
                    preco = float(input("Digite o preço do produto:"))                   
                    id = len(produto1) +1
                    produto = {
                        "id": id,
                        "nome": nome,
                        "preço": preco
                    }
                    produto1.append(produto)

                    with open("produtos.json","w",encoding="utf-8") as prod:
                        json.dump(produto1, prod, indent= 2)
                    
    elif op == "2":
                with open("produtos.json","r", encoding="utf-8") as p:
                    for x, v in enumerate(p):
                        print(x,v)
    elif op == "3":
                    with open("produtos.json", "r", encoding="utf-8") as p:
                        produto1 = json.load(p)
                    for i in produto1:
                        remover = input("Insira o produto que deseja remover:")
                        if remover == i["nome"]:
                            produto1.remove(i)
                            with open("produtos.json", "w", encoding="utf-8") as newproduto:
                                json.dump(produto1 , newproduto, indent=2)






