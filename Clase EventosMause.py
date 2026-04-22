from tkinter import *

class EventosMouse(Frame):
    def __init__(self):
        Frame.__init__(self)
        self.pack(expand=YES, fill=BOTH)

        self.master.title("Eventos con el Mouse")
        self.master.geometry("400x250")

        # para mostrar posición del mouse
        self.posicionMouse = StringVar()
        self.etiq_posicion = Label(self, textvariable=self.posicionMouse)
        self.etiq_posicion.pack(side=BOTTOM)

        # vinculación de eventos
        self.bind("<Button-1>", self.botonPresionado)
        self.bind("<ButtonRelease-1>", self.botonSoltado)
        self.bind("<Enter>", self.entraVentana)
        self.bind("<Leave>", self.saleVentana)
        self.bind("<B1-Motion>", self.arrastrarMouse)

    def botonPresionado(self, event):
        self.posicionMouse.set(
            "Presionado en [" + str(event.x) + ", " + str(event.y) + "]"
        )

    def botonSoltado(self, event):
        self.posicionMouse.set(
            "Soltado en [" + str(event.x) + ", " + str(event.y) + "]"
        )

    def entraVentana(self, event):
        self.posicionMouse.set("Mouse dentro de la ventana")

    def saleVentana(self, event):
        self.posicionMouse.set("Mouse fuera de la ventana")

    def arrastrarMouse(self, event):
        self.posicionMouse.set(
            "Se arrastra Mouse en [" + str(event.x) + ", " + str(event.y) + "]"
        )


def main():
    EventosMouse().mainloop()


if __name__ == "__main__":
    main()