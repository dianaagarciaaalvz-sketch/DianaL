num1 = int(input("Lápices comprados: "))

if num1 >= 100:
    precio = 0.80

elif num1 < 100 and num1 > 50:
    precio = 1.20

elif num1 >= 30 and num1 <= 50:
    precio = 1.50

else:
    precio = 2.10

total = num1 * precio

print("Su total es de:", total)