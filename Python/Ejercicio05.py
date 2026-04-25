"""Ejercicio 5: Acceso a un servicio por edad (condicional doble)
Enunciado: Un servicio en línea exige que el usuario tenga 18 años o más para registrarse.
El sistema debe pedir la edad y mostrar el mensaje correspondiente. Adicionalmente, si la
persona es menor, debe indicar cuántos años le faltan para poder acceder (usando valor
absoluto).
Análisis previo:
• Entrada: edad (entero).
• Proceso: si edad ≥ 18 → permitir acceso; sino → denegar y mostrar años faltantes.
• Aquí aprovechamos Math.Abs (C#) / abs (Python) para obtener la diferencia siempre
positiva"""
#solicitar la edad
edad = int(input("Ingresa tu edad: "))
#aplicamos la condicion
if edad >= 18:
    print("Acceso permitido. Bienvenido al servicio.")
else:
    falta = abs(18 - edad)
    print(f"Acceso denegado. Te faltan {falta} año(s) para poder acceder.")