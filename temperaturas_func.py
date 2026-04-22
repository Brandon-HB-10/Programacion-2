import tkinter as tk
from tkinter import ttk

def convertir_temp():
    temp_celsius = float(caja_temp_celsius.get())
    temp_kelvin = temp_celsius +273.15
    temp_fahrenheit = temp_celsius*1.8+32
    etiqueta_temp_kelvin.config(text=f"Temperatura em |K:{temp_kelvin}")
    etiqueta_temp_fahrenheit.config(text=f"Temperatura en F: {temp_fahrenheit}")

ventana = tk.Tk()
ventana.title("conversion de temperatura")
ventana.config(width=350, height=250)
ventana.resizable(True, True)

etiqueta_temp_celsius = ttk.Label(text="Temperatura en C:")
etiqueta_temp_celsius.pack(expand= True, fill =tk.BOTH,padx=10,pady=10)

caja_temp_celsius = ttk.Entry()
caja_temp_celsius.pack(expand= True, fill =tk.BOTH,padx=10,pady=10)

boton_convertir = ttk.Button(text="Convertir", command=convertir_temp)
boton_convertir.pack(expand= True, fill =tk.BOTH,padx=10,pady=10)

etiqueta_temp_kelvin = ttk.Label(text="Temperatura en K: n/a")
etiqueta_temp_kelvin.pack(expand= True, fill =tk.BOTH,padx=10,pady=10)

etiqueta_temp_fahrenheit = ttk.Label(text="Temperatura en F: n/a")
etiqueta_temp_fahrenheit.pack(expand= True, fill =tk.BOTH,padx=10,pady=10)

ventana.mainloop()