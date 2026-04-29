poltrona = ["Livre","Livre","Livre","Livre","Livre"]
while True:
   for indice, listapoltrona in enumerate(poltrona):
    print(f"{indice} - {listapoltrona}")
   numero = int(input("Digite a numeração da poltrona 0 - 4:"))
   if poltrona[numero] == "Ocupado":
       print(f"Tente novamente")
       
   else:
       poltrona.pop(numero)
       poltrona.insert(numero, "Ocupado")
       print(poltrona)



