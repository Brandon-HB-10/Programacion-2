from tkinter import *
import Pmw
import sys

class MenuBarra(Frame):
    def __init__(self):
        Frame.__init__(self)
        Pmw.initialise()
        self.pack(expand=YES, fill=BOTH)
        self.master.title("Ejemplo de barra de Menu")
        self.master.geometry("500x200")

        self.miTip = Pmw.Balloon(self)
        self.opciones = Pmw.MenuBar(self, balloon=self.miTip)
        self.opciones.pack(fill=X)

        # Menú Archivo
        self.opciones.addmenu("Archivo", "Salir")
        self.opciones.addmenuitem("Archivo", "command",
                                 command=self.salir, label="Salir")

        # Menú Formato
        self.opciones.addmenu("Formato", "Cambia fuente/color")
        self.opciones.addcascademenu("Formato", "Color")
        self.opciones.addmenuitem("Formato", "separator")
        self.opciones.addcascademenu("Formato", "Fuente")

        # Colores
        colores = ["Negro", "Azul", "Rojo", "Verde"]
        self.color = StringVar()
        self.color.set(colores[0])

        for c in colores:
            self.opciones.addmenuitem("Color", "radiobutton",
                                     label=c,
                                     command=self.cambiaColor,
                                     variable=self.color)

        # Fuentes
        fuentes = ["Times", "Courier", "Helvetica"]
        self.fuente = StringVar()
        self.fuente.set(fuentes[0])

        for f in fuentes:
            self.opciones.addmenuitem("Fuente", "radiobutton",
                                     label=f,
                                     command=self.cambiaFuente,
                                     variable=self.fuente)

        # Separador
        self.opciones.addmenuitem("Fuente", "separator")

        # Checkbuttons
        self.negrita = BooleanVar()
        self.opciones.addmenuitem("Fuente", "checkbutton",
                                 label="Negrita",
                                 command=self.cambiaFuente,
                                 variable=self.negrita)

        self.cursiva = BooleanVar()
        self.opciones.addmenuitem("Fuente", "checkbutton",
                                 label="Cursiva",
                                 command=self.cambiaFuente,
                                 variable=self.cursiva)

        # Canvas
        self.despliega = Canvas(self, bg="white")
        self.despliega.pack(expand=YES, fill=BOTH)

        self.texto = self.despliega.create_text(
            250, 100, text="Texto Ejemplo", font="Times 48"
        )

    def cambiaColor(self):
        queColor = self.color.get()

        if queColor == "Negro":
            nuevo = "black"
        elif queColor == "Azul":
            nuevo = "blue"
        elif queColor == "Rojo":
            nuevo = "red"
        elif queColor == "Verde":
            nuevo = "green"

        self.despliega.itemconfig(self.texto, fill=nuevo)

    def cambiaFuente(self):
        nuevaFuente = self.fuente.get() + " 48"

        if self.negrita.get():
            nuevaFuente += " bold"

        if self.cursiva.get():
            nuevaFuente += " italic"

        self.despliega.itemconfig(self.texto, font=nuevaFuente)

    def salir(self):
        sys.exit()

def main():
    MenuBarra().mainloop()

if __name__ == "__main__":
    main()