import tkinter as tk
from tkinter import messagebox

# Ventana principal
root = tk.Tk()
root.title("Sistema de Cafetería")
root.geometry("500x600")

# ------------------------
# Etiquetas y Entradas
# ------------------------
tk.Label(root, text="Nombre del cliente").pack()
entry_nombre = tk.Entry(root)
entry_nombre.pack()

tk.Label(root, text="Producto").pack()
entry_producto = tk.Entry(root)
entry_producto.pack()

tk.Label(root, text="Cantidad").pack()
entry_cantidad = tk.Entry(root)
entry_cantidad.pack()

# ------------------------
# Botones de Radio
# ------------------------
tk.Label(root, text="Tamaño de bebida").pack()
tamano = tk.StringVar()

tk.Radiobutton(root, text="Chico", variable=tamano, value="Chico").pack()
tk.Radiobutton(root, text="Mediano", variable=tamano, value="Mediano").pack()
tk.Radiobutton(root, text="Grande", variable=tamano, value="Grande").pack()

# ------------------------
# Checkboxes
# ------------------------
tk.Label(root, text="Extras").pack()

azucar = tk.IntVar()
leche = tk.IntVar()
hielo = tk.IntVar()

tk.Checkbutton(root, text="Azúcar", variable=azucar).pack()
tk.Checkbutton(root, text="Leche", variable=leche).pack()
tk.Checkbutton(root, text="Hielo", variable=hielo).pack()

# ------------------------
# Lista desplegable
# ------------------------
tk.Label(root, text="Tipo de bebida").pack()

opciones = ["Café", "Té", "Chocolate"]
bebida = tk.StringVar()
bebida.set(opciones[0])

menu = tk.OptionMenu(root, bebida, *opciones)
menu.pack()

# ------------------------
# Listbox (cuadro de lista)
# ------------------------
tk.Label(root, text="Lista de pedidos").pack()

lista_pedidos = tk.Listbox(root)
lista_pedidos.pack()

# ------------------------
# Funciones
# ------------------------
def agregar_pedido():
    nombre = entry_nombre.get()
    producto = entry_producto.get()
    cantidad = entry_cantidad.get()

    if nombre == "" or producto == "" or cantidad == "":
        messagebox.showerror("Error", "Llena todos los campos")
        return

    pedido = f"{producto} x{cantidad} ({tamano.get()})"
    lista_pedidos.insert(tk.END, pedido)

    messagebox.showinfo("Éxito", "Pedido agregado correctamente")

def confirmar_compra():
    if lista_pedidos.size() == 0:
        messagebox.showerror("Error", "No hay pedidos")
        return

    messagebox.showinfo("Compra", "Compra confirmada")

    # Ventana NO modal
    ventana = tk.Toplevel(root)
    ventana.title("Resumen del pedido")

    tk.Label(ventana, text="Resumen:").pack()

    for i in lista_pedidos.get(0, tk.END):
        tk.Label(ventana, text=i).pack()

def cancelar():
    root.quit()

# ------------------------
# Botones
# ------------------------
tk.Button(root, text="Agregar pedido", command=agregar_pedido).pack(pady=5)
tk.Button(root, text="Confirmar compra", command=confirmar_compra).pack(pady=5)
tk.Button(root, text="Cancelar", command=cancelar).pack(pady=5)

# Ejecutar
root.mainloop()