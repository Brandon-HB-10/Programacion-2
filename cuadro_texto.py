from tkinter import *

#Funcion para obtener el texto
def mostrar_texto():
    #"1.0" significa linea 1 , caracter 0
    contenido = cuadro_texto.get("1.0", END)
    print(contenido)
root = Tk()
root.title("Ejemplo de caja de texto")

#crear el widget de texto
cuadro_texto = Text(root, height=5, width=40)
cuadro_texto.pack(pady=10)


#Insertar texto inicial
cuadro_texto.insert(END, "Escribe aqui...\nNueva Linea")

#Boton para mostrar el contenido
boton = Button(root,text="oBTENER TEXTO", command=mostrar_texto)
boton.pack(pady=5)
root.mainloop()