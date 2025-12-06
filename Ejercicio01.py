salario_base = float(input("Ingresa el salario base: "))
horas_extras = float(input("Ingresa las horas extras: "))
pago_hora_extra = float(input("Ingresa el pago por hora extra: "))
bono = float(input("Ingresa el bono: "))
afp = float(input("Ingresa el porcentaje de AFP: "))
salud = float(input("Ingresa el porcentaje de Salud: "))
salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono

descuentos_totales = (salario_base * afp / 100) + (salario_base * salud / 100)

salario_neto = salario_base + (horas_extras * pago_hora_extra) + bono - descuentos_totales

print(f"Salario bruto (sin descuentos): {salario_bruto}")
print(f"Descuentos totales: {descuentos_totales}")
print(f"Salario neto: {salario_neto}")
