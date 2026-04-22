from tkinter import *

root =Tk ()
root.title("Vnetana principal")
root.geometry("250x200")

def seleccion():
    etiqueta = Label (root,text=control.get()).pack()

control = StringVar()
opcion_1 = Checkbutton(root,text="Opcion 1", variable=control, onvalue="Opcion 1 seleciocnar", 
                       offvalue="Opcion 1 no selecionar")

opcion_1.pack()
opcion_1.deselect()
muestra_seleccion = Button(root,text="Mostrar selecion ", command=seleccion).pack()

root.mainloop()