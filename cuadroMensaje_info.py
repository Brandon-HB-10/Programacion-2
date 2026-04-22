from tkinter import *
from tkinter.messagebox import *
root = Tk()
root.title("Titulo de la ventana principal")
root.iconbitmap()

def muestra_ventana():
 showinfo("Titulo de cuadro de Mensaje")
 "mensaje al usuario en el cuadro de dialogo"

 boton1 = Button(root, text="Enviar", command=muestra_ventana, width=75).pack()
 root.mainloop()
 def Accion_3():
    if entrada_1.get() == "" or entrada_3.get() == "":
        showwarning("Error", "Completa los campos primero")
        return
    
    if not datos_guardados:
        showwarning("Error", "Primero presiona Guardar Datos")
        return
    
    showinfo("Feliz Cumpleaños ",f"Nombre: {entrada_1.get()}\n\nDedicatoria:\n{entrada_3.get()}")