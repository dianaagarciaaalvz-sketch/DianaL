horas = 8
quin = 15
pago = 50
com = 0.02
imss = 0.015
ispt = 0.012

salario = horas * quin * pago
comp = salario * com
des_imss = salario * imss
des_ispt = salario * ispt
neto = salario - comp - des_imss - des_ispt

print("El salario bruto es", salario)
print("La compensación es", comp)
print("La  descuento IMSS es", des_imss)
print("La descuento ISPT es", des_ispt)
print("El salario neto es", neto)