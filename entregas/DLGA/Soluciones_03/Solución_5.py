for i in range(1, 11):

    cal = float(input("Ingresa una calificación: "))

    while cal < 6 or cal > 10:
        print("Invalido, intenta otra vez")
        cal = float(input("Ingresa una calificación: "))

    print("Calificación aceptada:", cal)