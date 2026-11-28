res = input("¿Deseas continuar? S/N: ").upper()
while res == "S":
    res = input("¿Quieres continuar? S/N: ").upper()

    if res == "N":
        print("Ha salido del programa")