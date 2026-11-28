num1 = int(input("Horas trabajadas: "))

if num1 <= 40:
    precio = 50
    total = num1 * precio

else:
    num2 = num1 - 40
    precio = 40 * 50
    rest = num2 * 70
    total = rest + precio

print("Su total es de:", total)