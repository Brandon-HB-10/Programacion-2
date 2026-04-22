from tkinter import Tk,  Label

filas = 3
columnas = 4
root=Tk()
root.title("Grid con configurar row y column")

for fila in range (filas):
    root.rowconfigure(fila,weight=1)
    for columna in range(columnas):
        etiqueta = Label(root,text="Etiqueta" + str(fila) + str(columna), bg="yellow")
        etiqueta.grid(row=fila, column=columna, padx=2, pady=2)
        #etiqueta.grid(row=fila,column=columna, padx=2,pady=2, sticky="we")
        root.columnconfigure(columna, weight=1)

root.mainloop()