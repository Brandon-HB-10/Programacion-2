import tkinter as tk
from tkinter import ttk

#funcion que se ejecuta al precionar el boton
def obtener_texto():
    texto = campo_entrada.get() #captura el texto
    label_resultado.config(text=f"ingrese: {texto}")

#configuracion de la ventana principal
ventana = tk.Tk()
ventana.title("Caja de entrada ttk")
ventana.geometry("300x150")

#Creacion del cuadro ded entrada (Entry)
campo_entrada = ttk.Entry(ventana)
campo_entrada.pack(pady=10)

#Boton para activar la accion 
boton = ttk.Button(ventana, text="Enviar ", command=obtener_texto)
boton.pack(pady=5)

#etiqueta para mostrar el resultado
label_resultado = ttk.Label(ventana, text=" ")
label_resultado.pack(pady=10)

ventana.mainloop()