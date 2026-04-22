from tkinter import *
root = Tk()
root.title("Gestor pack con Expand")
root.geometry("400x300") #Tamaño inicial

#crear eriquetas con colores para visualizar el espacio
etiqueta1 = Label(root,text="Etiqueta1 (Expand y Fill)", bg="yellow",fg="red")
etiqueta2 = Label(root,text="Etiqueta2 (Sin Expand )",bg="blue", fg="white")
etiqueta3 = Label(root,text="Etiqueta2 (Expand)",bg="green", fg="white")

''' expand=True: El widget solicita espacio extra del padre
fill="both": El widget rellena todo el espacio asignado(horizontal y vertical)'''

#etiqueta se expandira y rellenara al espacio vertical y horizontal 
etiqueta1.pack(expand=True, fill="both", pady=10)

#etiqueta2 no se expande, mantiene su tamaño
etiqueta2.pack(fill="x", pady=5)

#etiqueta3 se expande , ocupa espacio en la direccion
#predeterminada
etiqueta3.pack(expand=True, pady=10)

root.mainloop()