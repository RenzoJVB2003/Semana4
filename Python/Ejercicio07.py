"""Ejercicio 7: Promedio final del alumno (2 mejores prácticas)
Enunciado: El sistema de notas descarta la práctica más baja de tres y calcula el promedio
combinando: examen parcial + examen final + promedio de las 2 mejores prácticas.
Fórmula: prom_prac = (p1 + p2 + p3 - min(p1,p2,p3)) / 2
prom_final = (parcial + final + prom_prac) / 3
Clasificación
• prom_final >= 18 → Excelente
• prom_final >= 14 → Bueno
• prom_final >= 10 → Regular
• prom_final < 10 → Deficiente
Pista C#: usa Math.Min(p1, Math.Min(p2, p3)) para encontrar la menor práctica.
Pista Python: usa min(p1, p2, p3).
Resultado esperado: Parcial=16, Final=14, P1=12, P2=18, P3=10"""
#solicitamos las notas
parcial = float(input("Nota parcial: "))
final   = float(input("Nota final: "))
p1      = float(input("Práctica 1: "))
p2      = float(input("Práctica 2: "))
p3      = float(input("Práctica 3: "))
#procesos
prom_prac = (p1 + p2 + p3 - min(p1, p2, p3)) / 2
prom_final = (parcial + final + prom_prac) / 3

# aplicamos condiciones en las calificaciones
if prom_final >= 18:
    calificacion = "Excelente"
elif prom_final >= 14:
    calificacion = "Bueno"
elif prom_final >= 10:
    calificacion = "Regular"
else:
    calificacion = "Deficiente"
#mostramos
print(f"Promedio prácticas: {prom_prac:.2f}")
print(f"Promedio final:     {prom_final:.2f}")
print(f"Calificación:       {calificacion}")