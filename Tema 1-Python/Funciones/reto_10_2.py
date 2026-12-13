# Python de Cero a Experto · 2º SMR (módulo optativo)
# 10. Funciones · Reto 10.2: Pares en un rango
#
# Crea la función es_par(n) que devuelva True si n es par. Pide dos números a y b y muestra, en una línea separados por espacios, los pares entre ellos (ambos incluidos) usando la función.
#
# Con 3 y 10:
#
# 4 6 8 10
#
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

def es_par(n):
    return n % 2 == 0

a = int(input("Desde: "))
b = int(input("Hasta: "))
pares = []
for n in range(a, b + 1):
    if es_par(n):
        pares.append(n)
print(*pares)