# Python de Cero a Experto · 2º SMR (módulo optativo)
# 10. Funciones · Reto 10.3: Contar vocales con función
#
# Crea la función contar_vocales(texto) que devuelva cuántas vocales tiene un texto (mayúsculas y minúsculas, sin contar tildes). Pide un texto y muestra Vocales: 4.
#
# Para que cuente en tu nota, resuélvelo en la web y pulsa «Ejecutar y comprobar».

# Escribe aquí tu solución

def contar_vocales(texto):
    contador = 0
    for letra in texto.lower():
        if letra in "aeiou":
            contador = contador + 1
    return contador

texto = input("Texto: ")
print("Vocales:", contar_vocales(texto))