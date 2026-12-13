# Pide nombre y edad, calcula la edad dentro de 10 años y muestra el resultado. Escribe tu código y te lo corrijo.
nombre = input("Introduzca su nombre: ")
edad = int(input("Introduzca su edad: "))

suma = edad + 10
print (f"Tu edad dentro de 10 años será {suma}")
# Crea un programa que:
# 1. Pida un número entero.
# 2. Compruebe si es positivo, negativo o cero.
# 3. Muestre el mensaje correspondiente.

a = int(input("Introduce un numero"))

if a > 0:
    print ("Su numero es positivo")
elif a < 0:
    print ("Su numero es negativo")
else:
    print ("Su numero es 0")

# Crea un programa que:
# 1. Pida un número entero.
# 2. Compruebe si es par o impar.
# 3. Muestre el resultado.

a = int(input("Introduce un numero"))

if a % 2 == 0:
    print("Su numero es par")
else:
    print("Su numero es impar")

# Ejercicio 6: Mayor de dos números
# 1. Pide dos números enteros (a y b).
# 2. Comprueba cuál es mayor.
# 3. Si son iguales, muestra un mensaje indicando que son iguales.

a = int(input("Introduzca el primer numero"))
b = int(input("Introduzca el segundo numero"))

if a > b:
    print (f"{a} es mayor que {b}")
elif a < b:
    print (f"{a} es menor que {b}")
else:
    print ("Los numeros son iguales")

# Crea un programa que:
# 1. Empiece con una variable suma = 0.
# 2. Utilice un while para recorrer los números del 1 al 5.
# 3. Vaya sumando cada número a la variable suma.
# 4. Al terminar, muestre el resultado.

numero = int(input("Introduce un numero: "))
suma = 1
contador = numero + suma

if contador > 5:
    break

# Crea un programa que muestre los números del 10 al 1 y, al terminar, muestre "¡Despegue!
# Pistas:
# - Empieza con contador = 10.
# - Utiliza while.
# - En cada repetición tienes que restar 1 al contador.
# - Cuando termine el bucle, muestra el mensaje.

contador = 10

while contador >= 1:
    print(contador)
    contador = contador - 1

print("¡Despegue!")

# Ejercicio 15 — Mezclamos for e if
# Pide un número al usuario y muestra todos los números pares desde el 1 hasta ese número.

numero = int(input("Introduce un numero: "))

for i in range(1, numero + 1):
    if i % 2 == 0:
        print(i)

# Ejercicio 16: crea un programa que pida 5 números al usuario y calcule su suma utilizando for.

suma = 0

for i in range(5):
    numero = int(input("Introduce un numero: "))
    print(i + 1)

