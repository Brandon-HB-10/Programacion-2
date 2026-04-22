from tkinter import *
from tkinter import messagebox

class BotonesRadio (Frame):
    """Los radio botones controlan el estilo de la fuente"""
    def __init__(self):
        """Se crea un cuadro de entrada con 4 radio Botenes"""
        
        Frame.__init__(self)
        self.pack(expand= YES, fill= BOTH)
        self.master.title("Clase Radio Botones")
        
        self.marco1 = Frame(self)
        self.marco1.pack()
        
        self.ent = Entry(self.marco1, width=40, font="Arial 10")
        self.ent.insert(INSERT, "Texto quee cambia el estilo de fuente")
        self.ent.pack(padx=5, pady=5)
        self.marco2 = Frame(self)
        self.marco2.pack()
        
        tiposEstilo=["Normal","Negrita","Cursiva","Negrita/Cursiva"]
        self.estilo = StringVar()
        
        #Seleccion Inicial
        self.estilo.set(tiposEstilo[0])
        
        #crea el grupo de radio Botones
        for est in tiposEstilo:
            botonR = Radiobutton(self.marco2, text= est, variable= self.estilo, value= est, command= self.cambiaEstilo)
            botonR.pack(side= LEFT, padx=5, pady=5)
            
    def cambiaEstilo(self):
        """Cambia la fuente con estilo seleccionado"""
        fuente = "Arial 10"
        
        if self.estilo.get() == "Negrita":
            fuente += " bold"
        elif self.estilo.get() == "Cursiva":
            fuente += " italic"
        elif self.estilo.get() == "Negrita/Cursiva":
            fuente += " bold italic"
            
        self.ent.config(font= fuente)
        
def main():
    BotonesRadio().mainloop()
    
if __name__ == "__main__":
    main()