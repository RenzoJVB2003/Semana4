"""Ejercicio 4: Sueldo final de un empleado (condición anidada)
Enunciado: Este ejercicio combina dos if–else anidados: uno para la categoría y otro para
los años de servicio. Completa únicamente las condiciones y los valores numéricos."""
#definimos una funcion 
def calcular_sueldo(categoria, horas, años):
    #Condicionales de categoria y tarifa
    if categoria == "A":
        tarifa = 33.50
    elif categoria == "B":
        tarifa = 29.80
    elif categoria == "C":
        tarifa = 25.70
    else:
        tarifa = 0
    # definimos la bonificacion y años
    if años <= 3:
        bonif = 0.00
    elif años <= 10:
        bonif = 0.10
    elif años <= 17:
        bonif = 0.20
    else:
        bonif = 0.30
     # procesos 
    sueldo_base = tarifa * horas
    sueldo_final = sueldo_base * (1 + bonif)
    return sueldo_base, bonif * 100, sueldo_final
#solicitamos la categoria
categoria = input("Ingresa categoría (A/B/C): ")
horas     = float(input("Horas trabajadas: "))
años     = int(input("Años de servicio: "))

base, bonif_pct, total = calcular_sueldo(categoria, horas, años)
print(f"Sueldo base:  S/.{base:.2f}")
print(f"Bonificación: {bonif_pct:.0f}%")
print(f"Sueldo final: S/.{total:.2f}")