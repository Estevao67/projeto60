nomeFuncionario = str(input("Insira nome do funcionário:"))
salárioAtual = float(input("Salário atual:"))
tempoDeEmpresa = int(input("Tempo de empresa:"))
notaDeDesempenho = int(input("Desempenho:"))

if notaDeDesempenho < 0 or notaDeDesempenho > 10 :
    print (f"Nota Inválida")
elif salárioAtual <= 0 :
    print (f"Salário Inválido")
elif tempoDeEmpresa < 0 :
    print (f"Tempo Inválido")
else : 
    StopIteration

################################ ELIF = ELSE IF
## Funcionário Classificação
## 20%

if notaDeDesempenho >= 9 and tempoDeEmpresa >= 5 and salárioAtual < 5000.00:
    salário20 = salárioAtual + ((salárioAtual * 20) / 100)
    print(f"Funcionário: {nomeFuncionario}, sua  receberá 20% de aumento, seu salário será {salário20}$")
    
## 10%
elif notaDeDesempenho >= 7 and tempoDeEmpresa >= 2:
    salário10 = salárioAtual + ((salárioAtual * 10) / 100)
    print(f"Você receberá 10% de aumento, seu salário será {salário10}$")
    
## 5%
elif notaDeDesempenho >= 5:
    salário5 = salárioAtual + ((salárioAtual * 5) / 100)
    print(f"Você receberá 5% de aumento, seu salário será {salário5}$")
    
## Sem aumento
else :
    notaDeDesempenho < 5 
    print(f"Você não receberá aumento")

