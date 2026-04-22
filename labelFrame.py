import tkinter as tk
from tkinter import ttk

root=tk.Tk()

# LabelFrame: Contenedor con borde y titulo
frame=ttk.LabelFrame(root,text="Grupo de Opciones")
frame.pack(padx=10,pady=10)

def seleccion():
    etiqueta1 = ttk.Label(frame,text=control1.get()).pack()
    etiqueta2 = ttk.Label(frame,text=control2.get()).pack()
    etiqueta3 = ttk.Label(frame,text=control3.get()).pack()

control1 = tk.StringVar()
control2 = tk.StringVar()
control3 = tk.StringVar()

opcion_1 = ttk.Checkbutton(frame, text="Opcon 1 ", variable=control1, onvalue="Opcion 1 seleciona", offvalue="Opcion 1 no value ")
opcion_1.pack()
opcion_1.state(["selected"])

opcion_2 = ttk.Checkbutton(frame, text="Opcon 2 ", variable=control2, onvalue="Opcion 2 seleciona", offvalue="Opcion 2 no value ")
opcion_2.pack()
opcion_2.state(["selected"])

opcion_3 = ttk.Checkbutton(frame, text="Opcon 3 ", variable=control3, onvalue="Opcion 3 seleciona", offvalue="Opcion 3 no value ")
opcion_3.pack()
opcion_3.state(["selected"])

muestra_seleccion = ttk.Button(frame,text="Mostrar selecion ", command=seleccion).pack()




root.mainloop()
