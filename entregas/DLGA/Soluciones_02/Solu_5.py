num1 = int(input("Horas extras trabajadas: "))

if num1 <= 40:
    precio = 14

else :
    precio = 26

total = num1 * precio
print("Su salario es: ", total)