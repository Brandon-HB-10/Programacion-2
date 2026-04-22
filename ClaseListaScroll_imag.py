from py_compile import main
from tkinter import *
import Pmw
from PIL import Image , ImageTk

class ListaScroll (Frame):

    """ Lista deimagenes con area para mostrarlas """

    def __init__ (self, imagenes):
        Frame.__init__(self)
        Pmw.initialise()
        self.pack(expand = YES, fill = BOTH)
        self.master.title("Selecciona una imagen")

        self.imags = []

        #agrega objetos image a lista de imagenes 
        for i in imagenes:
            imags = ImageTk.PhotoImage(Image.open(i))
            self.imags.append(imags)
        
        #crea una lista con barra ed dezplazamiento vertical
        self.cuadLista = Pmw.ScrolledListBox(self, items = imagenes, listbox_height = 5, vscrollmode = "static",
                                            selectioncommand = self.cambiarImagen)
        self.cuadLista.pack(side = LEFT, expand = YES, fill = BOTH,
                            padx = 5, pady = 5)
        self.visualiza = Label (self,image = self.imags[0])
        self.visualiza.pack(padx=5, pady = 5)

    def cambiarImagen (self):
        """cambiar imagen en la etiqueta de acuerdo a la selecion actual """
        #obtinwnw una tupla con los indices de los elementos seleccionados
        selecImag = self.cuadLista.curselection()

        #configura etiqueta para ser mostrada
        if selecImag:
            elegida = int(selecImag[0])
            self.visualiza.configure(image = self.imags[elegida])

def main ():
    #contiene carpeta y nombre archivo con extencion
    arch_images = ["images.jpg", "3150ffaabda800da5d81e938a39b4c76.jpg",
                    "ee5a71c7ddf8647bd280e66cde3e1abd.jpg","54816c8934a485502c1e0bc2e6c7f1c6.jpg",
                    "9e8f31f2c35fab8ee8c2666e528d6bff.jpg","images (2).jpg",
                    "images (1).jpg","1e1527c02f6e4a49d10b8faaaa1c7d71.jpg",
                    "2b6636836c3f1f80c4a1618abb10c6b7.jpg","images (3).jpg",
                    "0-1.png"]
    ListaScroll(arch_images).mainloop()

if __name__ == "__main__":
    main()