"""Ejercicio 3: Clasificación de IMC (rangos + funciones matemáticas)
Enunciado: El Índice de Masa Corporal se calcula como IMC = peso / (estatura)². Clasifica
a la persona según la siguiente tabla:
Rango de IMC Clasificación Color de referencia
menor que 18.5 Bajo peso Azul
de 18.5 a menos de 25 Normal Verde
de 25 a menos de 30 Sobrepeso Amarillo
30 o más Obesidad Rojo
El programa debe mostrar el IMC redondeado a 2 decimales. Usa Math.Pow en C# y ** en
Python."""
# Solicitar datos peso y estatura 
peso = float(input("Ingresa tu peso en kg: "))
estatura = float(input("Ingresa tu estatura en metros: "))
#proceso del imc
imc = peso / (estatura ** 2)
#mostramos el imc redondeado
print(f"Tu IMC es: {imc:.2f}")
#clasificacion de peso
if imc < 18.5:
    print("Clasificación: Bajo peso")
elif imc < 25:
    print("Clasificación: Normal ")
elif imc < 30:
    print("Clasificación: Sobrepeso ")
else:
    print("Clasificación: Obesidad ")