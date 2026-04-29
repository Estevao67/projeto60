listaSenha = ["Senha01", "Senha02", "Senha03"]
novaSenha = (input("Insira nova senha:"))
if novaSenha in listaSenha:
    print(f"ERRO: Você já usou essa senha recentemente!")
else:
    listaSenha.append(novaSenha)
    listaSenha.pop(0)
print(f"{listaSenha}")


