from tkinter import *

class CanvasDibujo(Frame):
    def __init__(self):
        """crea un lienzo (Canvas) y vincula el método dibujar al arrastrar el mouse"""
        Frame.__init__(self)
        self.pack(expand=YES, fill=BOTH)
        self.master.title("Un programa simple para dibujar")
        self.master.geometry("300x150")

        self.etiq = Label(self, text="Arrastrar el mouse para dibujar")
        self.etiq.pack(side=BOTTOM)

        # crea el componente Canvas (lienzo)
        self.miCanvas = Canvas(self)
        self.miCanvas.pack(expand=YES, fill=BOTH)

        # vincula mouse al evento arrastrar mouse con boton izquierdo para miCanvas
        self.miCanvas.bind("<B1-Motion>", self.dibujar)

    def dibujar(self, event):
        # Crea un ovalo de radio 4 alrededor de la posicion del mouse
        x1, y1 = (event.x - 4), (event.y - 4)
        x2, y2 = (event.x + 4), (event.y + 4)
        self.miCanvas.create_oval(x1, y1, x2, y2, fill="black")

def main():
    CanvasDibujo().mainloop()

main()