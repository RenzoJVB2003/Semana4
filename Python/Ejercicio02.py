"""Ejercicio 2: Menú de opciones — switch (C#) y match-case (Python)
Enunciado: El usuario elige una opción numerada y el programa ejecuta la acción
correspondiente. En C# se usa switch.
En Python 3.10 se introdujo match-case, que es el equivalente moderno de switch (antes
no existía y se usaba if–elif)."""

#importar math para los jercicios de area
import math
#ponemos un while true para crear un bucle y poder solicitar otras areas hasta salir  con el 4 para romper el bucle
while True:
#escribimos las opciones del match (menu)
    print("Menú de operaciones")
    print("1. Calcular área de un círculo")
    print("2. Calcular área de un cuadrado")
    print("3. Calcular área de un triángulo")
    print("4. Salir")
#solicitamos una opcion de la tabla 1al 4
    opcion = int(input("Elige una opción (1-4): "))
#creamos el match de opciones de area
    match opcion:
        case 1:
            radio = float(input("Ingresa el radio del círculo: "))
            area = math.pi * radio ** 2
            print(f"Área del círculo: {area:.2f}")

        case 2:
            lado = float(input("Ingresa el lado del cuadrado: "))
            area = lado ** 2
            print(f"Área del cuadrado: {area:.2f}")

        case 3:
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            area = (base * altura) / 2
            print(f"Área del triángulo: {area:.2f}")
# en opcion 4 rompemos el bucle
        case 4:
            print("¡Hasta luego!")
            break
# esto es por si ponemos una opcion incorrecta 
        case _:
            print("Opción no válida. Intenta de nuevo.")