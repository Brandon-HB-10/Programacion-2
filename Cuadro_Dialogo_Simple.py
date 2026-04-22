import tkinter as tk
from tkinter import simpledialog

root=tk.Tk()
root.withdraw()  # oculta la ventana

# para texto (askstring)
nombre=simpledialog.askstring("Entrada","¿Cómo te llamas?")

# para enteros (askinteger)
edad=simpledialog.askinteger("Entrada","¿Cuál es tu edad?",minvalue=18,maxvalue=26)

# muestra entradas
if nombre and edad:
    print(f"Hola {nombre}, tienes {edad} años.")

else:
    print("Entrada cancelada o incompleta.")


root.mainloop()   