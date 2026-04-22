from tkinter import *

class CasillasVerificacion(Frame):
    """Casillas de verificación controlan estilo de fuente"""

    def __init__(self):
        # Un cuadro de entrada y 2 casillas de verificación
        Frame.__init__(self)
        self.pack(expand=YES, fill=BOTH)
        self.master.title("Clase Casillas de Verificación")

        # Marco 1 (Entry)
        self.marco1 = Frame(self)
        self.marco1.pack()

        self.ent = Entry(self.marco1, width=40, font="Arial 10")
        self.ent.insert(INSERT, "Texto que cambia estilo de fuente")
        self.ent.pack(padx=5, pady=5)

        # Marco 2 (Checkbuttons)
        self.marco2 = Frame(self)
        self.marco2.pack()

        # Variables de control booleanas
        self.negritaSelec = BooleanVar()
        self.cursivaSelec = BooleanVar()

        # Casilla de verificación "Negrita"
        self.opcNegrita = Checkbutton(
            self.marco2,
            text="Negrita",
            variable=self.negritaSelec,
            command=self.cambiaEstilo
        )
        self.opcNegrita.pack(side=LEFT, padx=5, pady=5)

        # Casilla de verificación "Cursiva"
        self.opcCursiva = Checkbutton(
            self.marco2,
            text="Cursiva",
            variable=self.cursivaSelec,
            command=self.cambiaEstilo
        )
        self.opcCursiva.pack(side=LEFT, padx=5, pady=5)

    def cambiaEstilo(self):
        fuente = "Arial 10"

        if self.negritaSelec.get():
            fuente += " bold"

        if self.cursivaSelec.get():
            fuente += " italic"

        self.ent.config(font=fuente)


def main():
    CasillasVerificacion().mainloop()


if __name__ == "__main__":
    main()