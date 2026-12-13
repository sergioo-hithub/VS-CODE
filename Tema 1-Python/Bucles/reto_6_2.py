# Python de Cero a Experto · 2º SMR (módulo optativo)
# 6. Bucles: while y for · Reto 6.2: Factorial
#
# Pide un número entero y muestra su factorial (el producto de 1 × 2 × … × n).
#
# Con 5:
#
# 5! = 120
#
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

n = int(input("Número: "))
resultado = 1
for i in range(1, n + 1):
    resultado = resultado * i
print(f"{n}! = {resultado}")