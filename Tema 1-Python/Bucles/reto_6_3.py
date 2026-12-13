# Python de Cero a Experto · 2º SMR (módulo optativo)
# 6. Bucles: while y for · Reto 6.3: Media hasta el cero
#
# Pide números (pueden tener decimales) hasta que el usuario escriba 0. Después muestra cuántos ha escrito (sin contar el 0) y su media.
#
# Con 4, 6, 2 y 0:
#
# Números: 3
# Media: 4.0
#
# Si el primero ya es 0, muestra solo No has escrito ningún número.
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

contador = 0
suma = 0
while True:
    n = float(input("Número (0 para terminar): "))
    if n == 0:
        break
    contador = contador + 1
    suma = suma + n
if contador == 0:
    print("No has escrito ningún número")
else:
    print("Números:", contador)
    print("Media:", suma / contador)
