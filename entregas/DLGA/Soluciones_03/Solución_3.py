num = int(input("Ingresa tu calificación: "))
while num > 10 or num < 1:
    print("Calificación no valida. Intentalo de nuevo.")

    num = int(input("Ingresa tu calificación: "))
    print("Calificación registrada:", num)
