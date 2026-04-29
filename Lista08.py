produtos = []
preços = []
soma = 0
remoçao = 0
while True:
      print(f"1 - Adicionar Produto")
      print(f"2 - Ver Carrinho")
      print(f"3 - Remover produto")
      print(f"4 - Encerrar")
      opcao = (int(input("Escolha uma opção:")))
      if opcao == 1:
            nomeProduto = input("Insira o nome do produto:")
            preçoProduto = float(input("Insira o valor do produto:"))
            produtos.append(nomeProduto)
            preços.append(preçoProduto)
      elif opcao == 2:
            for indice, item in enumerate (produtos):   
                  print(f"{indice} - {item} - {preços[indice]}")
            print(f"Total:{soma}")
      elif opcao == 3:
                indice = int(input("Remover item:"))
                produtos.pop(indice)
                preços.pop(indice)
      elif opcao == 4:
             for i in preços:
                    soma = soma + i
             print(f"Compra finalizada. Total:{soma}")
             break
             




                  
      