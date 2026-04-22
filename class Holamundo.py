from tkinter import Tk , Label

class Interfaz:
    def __init__(self):
        self.etiqueta = Label(text="\n  !Hola Mundo! \n")
        self.etiqueta.pack()

root = Tk()
mi_interfaz = Interfaz()
root.mainloop()