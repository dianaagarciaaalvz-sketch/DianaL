num1 = int(input("Balones comprados: "))

if num1 > 15:
    precio = 85

elif num1 > 10 and num1 == 15:
    precio = 92

else :
    precio = 99

total = num1 * precio
print("Su total es: ", total)