# Python de Cero a Experto · 2º SMR (módulo optativo)
# 9. Diccionarios · Reto 9.3: La mejor nota
#
# Pide el nombre y la nota de 3 alumnos (primero el nombre y luego la nota de cada uno), guárdalos en un diccionario y muestra quién tiene la mejor nota.
#
# Con Ane, 7.5, Jon, 9, Leire, 8:
#
# Mejor nota: Jon (9.0)
#
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

notas = {}
for i in range(3):
    nombre = input("Nombre: ")
    notas[nombre] = float(input("Nota: "))
mejor = ""
mejor_nota = -1
for nombre, nota in notas.items():
    if nota > mejor_nota:
        mejor = nombre
        mejor_nota = nota
print(f"Mejor nota: {mejor} ({mejor_nota})")