import tkinter as tk

def click_boton():
    print("Boton presionado")
root = tk.Tk()
root.title("Ejemplo de Botón")
root.geometry("200x100")

# Crear el botón
boton = tk.Button(root, text="Haz clic aquí", command=click_boton)

boton.pack(pady=10)


root.mainloop()