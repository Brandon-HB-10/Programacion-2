from tkinter import *

class Etiquetas(Frame):
    # Se crean 3 etiquetas
    def __init__(self):
        Frame.__init__(self)
        self.pack(expand=YES,fill=BOTH)
        self.master.title("Etiquetas")

        self.etiq1=Label(self,text="Etiqueta de texto")
        self.etiq1.pack()

        self.etiq2=Label(self,text="Etiqueta de texto e imagen bitmap")
        self.etiq2.pack(side=LEFT)

        # etiqueta imagen bitmap
        self.etiq3=Label(self,bitmap="warning")
        self.etiq3.pack(side=LEFT)

def main():
    Etiquetas().mainloop()

if __name__=="__main__":
    main()