saldo = 1000
limiteSaque = 500
nomeCliente = (input("Qual seu nome:"))
print(f"Boas vindas, {nomeCliente}, você tem {saldo}$ e seu limite de saque é {limiteSaque}$.")
senha_correta = 1234
senhaCorreta = int(input("Qual sua senha?"))
Saque = float(input("Qual valor do saque?"))
novoSaldo = saldo - Saque
if senhaCorreta == senha_correta:
    if Saque <= limiteSaque and  Saque <= saldo:
        if Saque > 0 and Saque % 10 == 0:        
            print(f"Você sacou {Saque}, e seu saldo agora é {novoSaldo}")
        else:
            print(f"Valor inválido para as notas disponíveis")
    elif Saque > saldo:
        print(f"Saldo insuficiente")
    elif Saque > limiteSaque:
        print(f"Você excedeu o limite")  
else:
    print(f"Senha incorreta, tente novamente")
