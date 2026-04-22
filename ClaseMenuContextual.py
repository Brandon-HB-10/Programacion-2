from tkinter import *


class MenuContextual(Frame):

    def __init__(self):
        # Crea un Menu sin agregarlo al Frame
        Frame.__init__(self)
        self.pack(expand=YES, fill=BOTH)
        self.master.title("Menu Contextual")
        self.master.geometry("300x200")

        # crea un frame con fondo blanco
        self.marco = Frame(self, bg="white")
        self.marco.pack(expand=YES, fill=BOTH)

        # crea menu independiente
        self.menu = Menu(self.marco, tearoff=0)
        colores = ["White", "Blue", "Yellow", "Red"]
        self.color = StringVar()
        self.color.set(colores[0])

        for c in colores:
            self.menu.add_radiobutton(label=c, variable=self.color, command=self.cambiaFondoColor)

        # se asocia menú contextual a boton derecho del mouse
        self.marco.bind("<Button-3>", self.menuContextual)

    def menuContextual(self, event):
        '''agrega el Menú al Frame'''
        self.menu.post(event.x_root, event.y_root)

    def cambiaFondoColor(self):
        '''cambia el color del fondo'''
        self.marco.config(bg=self.color.get())


def main():
    MenuContextual().mainloop()


if __name__ == "__main__":
    main()