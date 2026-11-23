import tkinter as tk
import random
from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Adivina el número")
window.geometry('550x300')

# lblTitle = Label(window, text="Juego de adivinar ", font=("Arial",18))
# lblTitle.config(bg="#000",fg="red",cursor="pencil", width=20)
# lblTitle.grid(column=0, row=0)

imageNormal = PhotoImage(file="Tema 1-Python/Tkinter/imagen/logo.png")
imageSmall = imageNormal.subsample(3, 3)
lblImagen = Label(window, image = imageSmall)
lblImagen.grid(column=0,row=0)

lblNumber = Label(window, text="Introduce un número del (1 al 10): ", font=("Arial,14"))
lblNumber.grid(column=0, row=1)

lblResult = Label(window, text="", font=("Arial,18"))
lblResult.grid(column=1, row=2)

txtNumber = Entry(window, width=10)
txtNumber.grid(column=1, row=1)


num_select = random.randint(1,10)

def clicked():

    num_intro = int(txtNumber.get())

    if (num_intro == num_select):

        messagebox.showinfo("Juego","Has acertado el número")
        lblResult.configure(text="")
    elif(num_intro < num_select):
        lblResult.configure(text="Has fallado el número es menor")
    else:
        lblResult.configure(text="Has fallado el número es mayor!!!")



btn = Button(window, text="Resultado", command=clicked)
btn.grid(column=2, row=1)


window.mainloop()