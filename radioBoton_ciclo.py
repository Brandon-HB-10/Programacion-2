from tkinter import *

root = Tk()

def actuliza (value):
    opcion_set = Label(root, text=value).pack()

titulo = Label(root,text="Selecciona una opcion .").pack()
opciones = [["Color rojo", "rojo"], ["Color  azul", "azul"],["Color verde", "verde"],["Color amarillo","amarillo"]]
colores = StringVar()
colores.set("rojo")

for opcion,valor in opciones:
    Radiobutton(root,text=opcion,value=valor,variable=colores).pack( )
boton_envia = Button(root, text="Enviar",command=lambda:actuliza(colores.get())).pack()

root.mainloop()