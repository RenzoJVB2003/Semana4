"""Ejercicio 6: Calificación cualitativa según promedio
Enunciado: Dado el promedio de un estudiante (0–20), asigna una calificación. Observa
que aquí se usan rangos, no valores exactos.
Por eso conviene usar:
• if - else if - else en C#
• if - elif - else en Python
Resultado esperado: 5 → Malo | 10 → Regular | 14 → Bueno | 15 → Excelente | -1 →
Valor inválido"""
#solicitamos el promedio
promedio = float(input("Ingresa el promedio (0-20): "))
#aplicamos la condiciones recibidas
if promedio < 0 or promedio > 20:
    calificacion = "Valor inválido"
elif promedio <= 5:
    calificacion = "Deficiente"
elif promedio <= 10:
    calificacion = "Regular"
elif promedio <= 14:
    calificacion = "Bueno"
else:
    calificacion = "Excelente"
#mostramos
print(f"Calificación: {calificacion}")