# Python de Cero a Experto · 2º SMR (módulo optativo)
# 5. Condicionales: if, elif, else · Reto 5.2: El mayor de tres
#
# Pide tres números enteros y muestra cuál es el mayor.
#
# Con 4, 9 y 2:
#
# El mayor es 9
#
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

a = int(input("Primer número: "))
b = int(input("Segundo número: "))
c = int(input("Tercer número: "))
if a >= b and a >= c:
    mayor = a
elif b >= c:
    mayor = b
else:
    mayor = c
print("El mayor es", mayor)
