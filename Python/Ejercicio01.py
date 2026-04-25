"""Ejercicio 1: Descuento por compra mínima (condicional simple)
Enunciado: Una tienda aplica un descuento del 10% sobre el monto de la compra
únicamente si el cliente gasta S/ 100 o más. Escribe un programa que lea el monto y
muestre el total a pagar luego del posible descuento.
Análisis previo:
• Entrada: monto (decimal, en soles).
• Proceso: si monto ≥ 100, aplicar descuento = monto × 0.10; sino, descuento = 0.
• Salida: total = monto − descuento."""

#solicitar monto
monto = float(input("Ingrese el monto de la compra : S/  "))

if monto >= 100:
    descuento = monto * 0.10
else:
    descuento = 0

total = monto - descuento

print(f"Monto : S/ {monto:.2f}")
print(f"Descuento:      S/ {descuento:.2f}")
print(f"Total a pagar:  S/ {total:.2f}")