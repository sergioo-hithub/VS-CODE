# Ejemplo 2: comprobar usuario y contraseña con cajas de texto
import tkinter as tk
from tkinter import messagebox

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Inicio de sesión")
ventana.geometry("250x100")

# Lista de usuarios (diccionario)
usuarios = {
    "pepe": "1234",
    "maria": "python",
    "luis": "hola"
}
# Esta función se ejecuta al pulsar el botón "Entrar"
def comprobar():
    usuario = caja_usuario.get()   # leemos lo escrito en la caja de usuario
    clave = caja_clave.get()       # leemos lo escrito en la caja de contraseña
    
    usuarios[usuario] = clave
    
    messagebox.showinfo("Registro", f"Registrado {usuario}, has entrado al sistema")







# Fila 0: etiqueta y caja de texto para el usuario
tk.Label(ventana, text="Usuario:").grid(row=0, column=0)
caja_usuario = tk.Entry(ventana)
caja_usuario.grid(row=0, column=1)

# Fila 1: etiqueta y caja de texto para la contraseña (show="*" oculta lo que escribes)
tk.Label(ventana, text="Contraseña:").grid(row=1, column=0)
caja_clave = tk.Entry(ventana, show="*")
caja_clave.grid(row=1, column=1)

# Fila 2: botón que llama a la función comprobar (en la columna de las cajas)
tk.Button(ventana, text="Entrar", command=comprobar).grid(row=2, column=1)

# Mantiene la ventana abierta
ventana.mainloop()