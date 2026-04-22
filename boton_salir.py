import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Pedido de Cafetería")
root.geometry("600x500")
root.configure(bg="#f5f5f5")

# =========================
# CONTENEDOR PRINCIPAL
# =========================
frame = tk.Frame(root, bg="white", padx=15, pady=15)
frame.pack(padx=20, pady=20, fill="both", expand=True)

# =========================
# ENTRADAS
# =========================
tk.Label(frame, text="Nombre del cliente:", bg="white").grid(row=0, column=0, sticky="w")
entry_nombre = tk.Entry(frame, width=30)
entry_nombre.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Producto:", bg="white").grid(row=1, column=0, sticky="w")
entry_producto = tk.Entry(frame, width=30)
entry_producto.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Cantidad:", bg="white").grid(row=2, column=0, sticky="w")
entry_cantidad = tk.Entry(frame, width=20)
entry_cantidad.grid(row=2, column=1, sticky="w")

# =========================
# TAMAÑO + EXTRAS (DIVIDIDO)
# =========================
sub_frame = tk.Frame(frame, bg="white")
sub_frame.grid(row=3, column=0, columnspan=2, pady=10)

# Tamaño
frame_tamano = tk.LabelFrame(sub_frame, text="Tamaño", bg="white", padx=10, pady=10)
frame_tamano.grid(row=0, column=0, padx=10)

tamano = tk.StringVar(value="Chico")

tk.Radiobutton(frame_tamano, text="Chico", variable=tamano, value="Chico", bg="white").pack(anchor="w")
tk.Radiobutton(frame_tamano, text="Mediano", variable=tamano, value="Mediano", bg="white").pack(anchor="w")
tk.Radiobutton(frame_tamano, text="Grande", variable=tamano, value="Grande", bg="white").pack(anchor="w")

# Extras
frame_extras = tk.LabelFrame(sub_frame, text="Extras", bg="white", padx=10, pady=10)
frame_extras.grid(row=0, column=1, padx=10)

azucar = tk.IntVar()
leche = tk.IntVar()
hielo = tk.IntVar()

tk.Checkbutton(frame_extras, text="Azúcar", variable=azucar, bg="white").pack(anchor="w")
tk.Checkbutton(frame_extras, text="Leche", variable=leche, bg="white").pack(anchor="w")
tk.Checkbutton(frame_extras, text="Hielo", variable=hielo, bg="white").pack(anchor="w")

# =========================
# LISTA + TIPO BEBIDA
# =========================
frame_lista = tk.Frame(frame, bg="white")
frame_lista.grid(row=4, column=0, columnspan=2, pady=10)

# Lista
tk.Label(frame_lista, text="Lista de pedidos:", bg="white").grid(row=0, column=0)

lista_pedidos = tk.Listbox(frame_lista, width=30, height=6)
lista_pedidos.grid(row=1, column=0, padx=10)

# Tipo bebida
tk.Label(frame_lista, text="Tipo de bebida:", bg="white").grid(row=0, column=1)

opciones = ["Café", "Té", "Chocolate"]
bebida = tk.StringVar(value=opciones[0])

menu = tk.OptionMenu(frame_lista, bebida, *opciones)
menu.grid(row=1, column=1, padx=10)

# =========================
# FUNCIONES
# =========================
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

    ventana = tk.Toplevel(root)
    ventana.title("Resumen")

    tk.Label(ventana, text="Resumen del pedido").pack()

    for i in lista_pedidos.get(0, tk.END):
        tk.Label(ventana, text=i).pack()

def cancelar():
    root.quit()

# =========================
# BOTONES
# =========================
frame_botones = tk.Frame(frame, bg="white")
frame_botones.grid(row=5, column=0, columnspan=2, pady=10)

tk.Button(frame_botones, text="Agregar pedido", bg="green", fg="white", command=agregar_pedido).grid(row=0, column=0, padx=5)
tk.Button(frame_botones, text="Confirmar", bg="blue", fg="white", command=confirmar_compra).grid(row=0, column=1, padx=5)
tk.Button(frame_botones, text="Cancelar", bg="red", fg="white", command=cancelar).grid(row=0, column=2, padx=5)

root.mainloop()