nome = input("Insira seu nome:")
ano_de_nascimento = int(input("Insira seu ano de nascimento:"))
mes_de_nascimento = int(input("Insira seu mes de nascimento:"))
idade = 2026 - ano_de_nascimento
meses = 12 * idade
print(f"Olá {nome}, você tem {idade} anos e {meses} !")
