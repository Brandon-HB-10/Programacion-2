from tkinter import *

class EventosTeclado(Frame):
    def __init__(self):
        """Eventos del teclado con bind()"""

        Frame.__init__(self)
        self.pack(expand=YES, fill=BOTH)

        self.master.title("Eventos con el Teclado")
        self.master.geometry("350x200")

        self.mensaje1 = StringVar()
        self.etiq1 = Label(self, textvariable=self.mensaje1)
        self.mensaje1.set("Presiona cualquier tecla o shift")
        self.etiq1.pack()

        self.mensaje2 = StringVar()
        self.etiq2 = Label(self, textvariable=self.mensaje2)
        self.mensaje2.set("")
        self.etiq2.pack()

        # vinculación con cualquier tecla
        self.master.bind("<KeyPress>", self.teclaPresionada)
        self.master.bind("<KeyRelease>", self.teclaSoltada)

        # vinculación con tecla específica (shift-izq)
        self.master.bind("<KeyPress-Shift_L>", self.shiftPresionada)
        self.master.bind("<KeyRelease-Shift_L>", self.shiftSoltada)

    def teclaPresionada(self, event):
        self.mensaje1.set("Tecla presionada: " + event.char)
        self.mensaje2.set("Esta tecla no es shift-izq")

    def teclaSoltada(self, event):
        self.mensaje1.set("Tecla soltada: " + event.char)
        self.mensaje2.set("Esta tecla no es shift-izq")
    def shiftPresionada(self, event):
        self.mensaje1.set("Shift presionada")
        self.mensaje2.set("Esta tecla es shift-izq")

    def shiftSoltada(self, event):
        self.mensaje1.set("Shift soltada")
        self.mensaje2.set("Esta tecla es shift-izq")

def main():
    EventosTeclado().mainloop()


if __name__== "__main__":
    main()