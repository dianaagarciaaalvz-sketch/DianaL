num1 = int(input("Bates comprados: "))

if num1 <= 10:
    precio = 250
    total = num1 * precio

else:
    num2 = num1 - 10
    precio = 10 * 250
    rest = num2 * 230
    total = rest + precio

print("Su total es de:", total)