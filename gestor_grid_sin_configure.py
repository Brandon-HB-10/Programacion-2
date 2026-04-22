from tkinter import Tk,  Label, TOP, BOTTOM, LEFT, RIGHT

filas = 3
columnas = 4
root=Tk()
root.title("Grid sin configurar row y column")

for fila in range (filas):
    for columna in range(columnas):
        etiqueta = Label(root,text="Etiqueta" + str(fila) + str(columna), bg="yellow")
        etiqueta.grid(row=fila, column=columna, padx=2, pady=2)

root.mainloop()