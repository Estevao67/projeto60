def pA(a,b):
    calculo = a / (b**2)
    if calculo < 18:
        return(f"Magro")
    elif calculo > 18 and calculo < 25:
        return(f"Normal")
    elif calculo > 25 and calculo < 30:
        return(f"Sobrepeso")
    


a = (float(input("Insira peso:")))
b = (float(input("Insira altura:")))

print(pA(a,b))