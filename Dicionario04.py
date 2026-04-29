cupons = {
    "DESC10": 10,
    "DESC20": 20,
    "DESC30": 30
    
}

cupom = input("Digite um cupom:")
if cupom in cupons:
    print(f"{cupom} Válido")
else:
    print(f"Cupom Inexistente")
