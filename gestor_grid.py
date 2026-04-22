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

root.mainloop()