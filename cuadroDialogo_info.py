from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Título de la ventana principal")
root.iconbitmap('')

def muestra_ventana():
    showerror("Título del cuadro de Mensaje","Mensaje al usuario en el cuadro de diálogo.")

Button(root,text="Enviar",command=muestra_ventana,width=75).pack()
root.mainloop()