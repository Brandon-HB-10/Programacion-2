from tkinter import *

root = Tk()
root.title("Usuario contraseña")


etiqueta = Label(root, text="Introduzca usuario")
etiqueta.grid(row=0, column=0, padx=10, pady=5)

entrada = Entry(root, width=40, bg="#2DD2AE", fg="firebrick", borderwidth=2)
entrada.grid(row=0, column=1, padx=10, pady=5)

etiqueta2 = Label(root, text="Introduzca contraseña")
etiqueta2.grid(row=1, column=0, padx=10, pady=5)

entrada2 = Entry(root, width=40, bg="#F00F1E", fg="firebrick", borderwidth=2, show="*")
entrada2.grid(row=1, column=1, padx=10, pady=5)

def click_boton():
    Label(root, text=f"Se almacenó '{entrada.get()}' correctamente.").grid(row=3, column=0, columnspan=2, pady=10)

boton1 = Button(root, text="ENVIAR", bg="light green", padx=20, pady=10, command=click_boton)
boton1.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()