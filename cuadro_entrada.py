from tkinter import *

root=Tk()

entrada = Entry(root)
entrada.grid(row=2,column=0)

def click_boton():
    texto = Label(root,text="Se envio correctamente").grid(row=2, column=0)

boton1 =Button(root, text="Enviar", bg="red", padx=100, pady=25, command=click_boton,).grid(row=1, column=0)

root.mainloop()