from tkinter import *

root = Tk()
root.title("Gestor grid")

#Marco 1
marco_principal1 = Frame()
marco_principal1.grid(row=0, column=0)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="red")

#Marco 2
marco_principal1 = Frame()
marco_principal1.grid(row=1, column=0)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="blue")

#Marco 3
marco_principal1 = Frame()
marco_principal1.grid(row=1, column=1)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="yellow")

#Marco 4
marco_principal1 = Frame()
marco_principal1.grid(row=2, column=0)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="green")

#Marco 5
marco_principal1 = Frame()
marco_principal1.grid(row=0, column=1)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="purple")

#Marco 6
marco_principal1 = Frame()
marco_principal1.grid(row=2, column=1)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="black")

#Crear un boton
boton1 = Button(root, text= "No preciones el boton ",fg="blue", bg="black", padx=100,pady=25,
                state=DISABLED).grid(row=1, column=2)

root.mainloop()