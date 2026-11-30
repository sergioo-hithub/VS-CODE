from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Iniciar Sesión")  
window.geometry('300x200')




lbl_title = Label(window, text="Iniciar Sesión", font=("Arial Bold", 20))
lbl_title.grid(column=1, row=0,)

lbl_user = Label(window, text="Usuario:")
lbl_user.grid(column=0, row=1)

txt_user = Entry(window, width=20)
txt_user.grid(column=1, row=1)

lbl_passw = Label(window, text="Contraseña:")  
lbl_passw.grid(column=0, row=2)

txt_passw = Entry(window, width=20)
txt_passw.grid(column=1, row=2)


lbl_resultado = Label(window, text="")
lbl_resultado.grid(column=1, row=4)

def sesion():
    user = txt_user.get()
    passw = txt_passw.get()
    if user == "Sergio" and passw == "1234":
        messagebox.showinfo("Inicio de sesión exitoso", "Todo correcto")
        lbl_resultado.config(text="Inicio de sesión exitoso")
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")
        lbl_resultado.config(text="Usuario o contraseña incorrectos")


btn_start = Button(window, text="Iniciar Sesión", command=sesion)
btn_start.grid(column=1, row=3)


window.mainloop()