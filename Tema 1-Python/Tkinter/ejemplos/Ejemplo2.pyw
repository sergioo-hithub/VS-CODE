import random
from tkinter import *


window = Tk()
window.title("Calculadora")
window.geometry('360x250')

lbl = Label(window, text="Introduce un número:  ", font=("Arial", 16))
lbl.grid(column=0, row=0)
lbl_Resultado = Label(window, text="", font=("Arial", 16))
lbl_Resultado.grid(column=1, row=1)

txt = Entry(window, width=8)
txt.grid(column=1, row=0)

num_adivinar = random.randint(1,10)

def calcular():

    resultado = int(txt.get()) 
    resultado = resultado * resultado

    lbl_Resultado.configure(text="El cuadrado es: " + str(resultado))



btn = Button(window, text="Calcular", command= calcular)
btn.grid(column=0, row=1)

window.mainloop()