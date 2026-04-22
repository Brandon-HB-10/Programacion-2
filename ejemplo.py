import tkinter as tk
from tkinter import messagebox, ttk

class CafeteriaApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Cafetería")
        self.root.geometry("900x650")
        self.root.configure(bg="black")

        # Variables
        self.tamano = tk.StringVar(value="Chico")
        self.bebida = tk.StringVar()

        self.crear_interfaz()

    # =========================
    # INTERFAZ
    # =========================
    def crear_interfaz(self):

        self.main = tk.Frame(self.root, bg="beige", bd=2, relief="groove")
        self.main.pack(padx=20, pady=20, fill="both", expand=True)

        tk.Label(self.main, text="Pedido de Cafetería",
                 font=("Arial", 16, "bold"), bg="beige").pack(pady=10)

        # FORMULARIO
        form = tk.Frame(self.main, bg="beige")
        form.pack(pady=10)

        tk.Label(form, text="Nombre:", bg="beige").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(form, width=30, bg="#2196F3")
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(form, text="Producto:", bg="beige").grid(row=1, column=0, sticky="w")
        self.entry_producto = tk.Entry(form, width=30, bg="#2196F3")
        self.entry_producto.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(form, text="Cantidad:", bg="beige").grid(row=2, column=0, sticky="w")
        self.entry_cantidad = tk.Entry(form, width=20, bg="#2196F3")
        self.entry_cantidad.grid(row=2, column=1, sticky="w")

        # SECCIÓN MEDIA
        medio = tk.Frame(self.main, bg="beige")
        medio.pack(pady=10)

        # Tamaño
        frame_tamano = tk.LabelFrame(medio, text="Tamaño", bg="#2196F3", padx=10, pady=10)
        frame_tamano.grid(row=0, column=0, padx=10)

        for t in ["Chico", "Mediano", "Grande"]:
            tk.Radiobutton(frame_tamano, text=t, variable=self.tamano,
                           value=t, bg="#2196F3").pack(anchor="w")

        # Extras
        frame_extras = tk.LabelFrame(medio, text="Extras", bg="#2196F3", padx=10, pady=10)
        frame_extras.grid(row=0, column=1, padx=10)

        self.azucar = tk.IntVar()
        self.leche = tk.IntVar()
        self.hielo = tk.IntVar()

        tk.Checkbutton(frame_extras, text="Azúcar", variable=self.azucar, bg="#2196F3").pack(anchor="w")
        tk.Checkbutton(frame_extras, text="Leche", variable=self.leche, bg="#2196F3").pack(anchor="w")
        tk.Checkbutton(frame_extras, text="Hielo", variable=self.hielo, bg="#2196F3").pack(anchor="w")

        # ABAJO
        abajo = tk.Frame(self.main, bg="#2196F3")
        abajo.pack(pady=10)

        # Lista
        frame_lista = tk.LabelFrame(abajo, text="Lista de pedidos", bg="#2196F3")
        frame_lista.grid(row=0, column=0, padx=10)

        scroll = tk.Scrollbar(frame_lista)
        scroll.pack(side="right", fill="y")

        self.lista_pedidos = tk.Listbox(frame_lista, width=30, height=6,
                                       yscrollcommand=scroll.set)
        self.lista_pedidos.pack()
        scroll.config(command=self.lista_pedidos.yview)

        # Bebida
        frame_bebida = tk.LabelFrame(abajo, text="Tipo de bebida", bg="#2196F3")
        frame_bebida.grid(row=0, column=1, padx=10)

        opciones = ["Café", "Té", "Chocolate", "capuchino"]
        self.bebida.set(opciones[0])

        combo = ttk.Combobox(frame_bebida, values=opciones,
                             textvariable=self.bebida, state="readonly")
        combo.pack(padx=10, pady=10)

        # BOTONES
        botones = tk.Frame(self.main, bg="white")
        botones.pack(pady=10)

        tk.Button(botones, text="Agregar", bg="#4CAF50", fg="white",
                  width=12, command=self.agregar_pedido).grid(row=0, column=0, padx=5)

        tk.Button(botones, text="Confirmar", bg="#2196F3", fg="white",
                  width=12, command=self.confirmar_compra).grid(row=0, column=1, padx=5)

        tk.Button(botones, text="Cancelar", bg="#f44336", fg="white",
                  width=12, command=self.cancelar).grid(row=0, column=2, padx=5)


    # =========================
    # FUNCIONES (MÉTODOS)
    # =========================
    def agregar_pedido(self):
        nombre = self.entry_nombre.get()
        producto = self.entry_producto.get()
        cantidad = self.entry_cantidad.get()

        if nombre == "" or producto == "" or cantidad == "":
            messagebox.showerror("Error", "Llena todos los campos")
            return

        pedido = f"{producto} x{cantidad} ({self.tamano.get()})"
        self.lista_pedidos.insert(tk.END, pedido)

        messagebox.showinfo("Éxito", "Pedido agregado correctamente")

    def confirmar_compra(self):
        if self.lista_pedidos.size() == 0:
            messagebox.showerror("Error", "No hay pedidos")
            return

        ventana = tk.Toplevel(self.root)
        ventana.title("Resumen del pedido")
        ventana.geometry("300x300")

        tk.Label(ventana, text="Resumen del pedido",
                 font=("Arial", 12, "bold")).pack(pady=10)

        for i in self.lista_pedidos.get(0, tk.END):
            tk.Label(ventana, text=i).pack()

        # INFO CAFETERÍA
        def ver_info():
            info = tk.Toplevel(ventana)
            info.title("Información de la cafetería")
            info.geometry("300x200")

            tk.Label(info, text="☕ Coffe insanos",
                     font=("Arial", 12, "bold")).pack(pady=5)
            tk.Label(info, text="📍 Calle Falsa 123, México").pack()
            tk.Label(info, text="📞 221-456-7890").pack()
            tk.Label(info, text="📷 Instagram: @coffee_insanidis").pack()
            tk.Label(info, text="📘 Facebook: Coffee insanidi Oficial").pack()

        tk.Button(ventana, text="Ver información de la cafetería",
                  bg="#0C030E", fg="white", command=ver_info).pack(pady=10)

    def cancelar(self):
        self.root.quit()


# =========================
# EJECUCIÓN
# =========================
root = tk.Tk()
app = CafeteriaApp(root)
root.mainloop()