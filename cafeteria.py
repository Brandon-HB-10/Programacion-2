import tkinter as tk
from tkinter import messagebox, ttk

class CafeteriaApp:

    def __init__(self, root):
        # Configuración inicial de la ventana principal
        self.root = root
        self.root.title("Sistema de Cafetería")   # Título de la ventana
        self.root.geometry("900x650")             # Tamaño de la ventana
        self.root.configure(bg="black")           # Color de fondo

        # Variables que almacenan opciones seleccionadas por el usuario
        self.tamano = tk.StringVar(value="Chico") # Tamaño por defecto de la bebida
        self.bebida = tk.StringVar()              # Tipo de bebida seleccionada

        # Llamada al método que construye toda la interfaz gráfica
        self.crear_interfaz()


    # INTERFAZ GRÁFICA
 
    def crear_interfaz(self):

        # Marco principal que contendrá todos los elementos de la interfaz
        self.main = tk.Frame(self.root, bg="beige", bd=2, relief="groove")
        self.main.pack(padx=20, pady=20, fill="both", expand=True)

        # Título dentro del marco principal
        tk.Label(self.main, text="Pedido de Cafetería",
                 font=("Arial", 16, "bold"), bg="beige").pack(pady=10)

 
        # FORMULARIO DE DATOS
  
        form = tk.Frame(self.main, bg="beige")
        form.pack(pady=10)

        # Campo para ingresar el nombre del cliente
        tk.Label(form, text="Nombre:", bg="beige").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(form, width=30, bg="#2196F3")
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=5)

        # Campo para ingresar el producto (ejemplo: café, pastel, etc.)
        tk.Label(form, text="Producto:", bg="beige").grid(row=1, column=0, sticky="w")
        self.entry_producto = tk.Entry(form, width=30, bg="#2196F3")
        self.entry_producto.grid(row=1, column=1, padx=10, pady=5)

        # Campo para ingresar la cantidad del producto
        tk.Label(form, text="Cantidad:", bg="beige").grid(row=2, column=0, sticky="w")
        self.entry_cantidad = tk.Entry(form, width=20, bg="#2196F3")
        self.entry_cantidad.grid(row=2, column=1, sticky="w")

   
        # SECCIÓN MEDIA (Opciones)
    
        medio = tk.Frame(self.main, bg="beige")
        medio.pack(pady=10)

        # Selección del tamaño de la bebida mediante botones de opción (RadioButtons)
        frame_tamano = tk.LabelFrame(medio, text="Tamaño", bg="#2196F3", padx=10, pady=10)
        frame_tamano.grid(row=0, column=0, padx=10)

        for t in ["Chico", "Mediano", "Grande"]:
            tk.Radiobutton(frame_tamano, text=t, variable=self.tamano,
                           value=t, bg="#2196F3").pack(anchor="w")

        # Selección de extras mediante casillas de verificación (CheckButtons)
        frame_extras = tk.LabelFrame(medio, text="Extras", bg="#2196F3", padx=10, pady=10)
        frame_extras.grid(row=0, column=1, padx=10)

        self.azucar = tk.IntVar()
        self.leche = tk.IntVar()
        self.hielo = tk.IntVar()

        tk.Checkbutton(frame_extras, text="Azúcar", variable=self.azucar, bg="#2196F3").pack(anchor="w")
        tk.Checkbutton(frame_extras, text="Leche", variable=self.leche, bg="#2196F3").pack(anchor="w")
        tk.Checkbutton(frame_extras, text="Hielo", variable=self.hielo, bg="#2196F3").pack(anchor="w")

        # SECCIÓN INFERIOR

        abajo = tk.Frame(self.main, bg="#2196F3")
        abajo.pack(pady=10)

        # Lista de pedidos con scrollbar para visualizar varios pedidos
        frame_lista = tk.LabelFrame(abajo, text="Lista de pedidos", bg="#2196F3")
        frame_lista.grid(row=0, column=0, padx=10)

        scroll = tk.Scrollbar(frame_lista)
        scroll.pack(side="right", fill="y")

        self.lista_pedidos = tk.Listbox(frame_lista, width=30, height=6,
                                       yscrollcommand=scroll.set)
        self.lista_pedidos.pack()
        scroll.config(command=self.lista_pedidos.yview)

        # Selección del tipo de bebida mediante un combobox (menú desplegable)
        frame_bebida = tk.LabelFrame(abajo, text="Tipo de bebida", bg="#2196F3")
        frame_bebida.grid(row=0, column=1, padx=10)

        opciones = ["Café", "Té", "Chocolate", "capuchino"]
        self.bebida.set(opciones[0])  # Valor por defecto

        combo = ttk.Combobox(frame_bebida, values=opciones,
                             textvariable=self.bebida, state="readonly")
        combo.pack(padx=10, pady=10)


        # BOTONES DE ACCIÓN

        botones = tk.Frame(self.main, bg="white")
        botones.pack(pady=10)

        # Botón para agregar pedido a la lista
        tk.Button(botones, text="Agregar", bg="#4CAF50", fg="white",
                  width=12, command=self.agregar_pedido).grid(row=0, column=0, padx=5)

        # Botón para confirmar compra y mostrar resumen
        tk.Button(botones, text="Confirmar", bg="#2196F3", fg="white",
                  width=12, command=self.confirmar_compra).grid(row=0, column=1, padx=5)

        # Botón para cancelar y cerrar la aplicación
        tk.Button(botones, text="Cancelar", bg="#f44336", fg="white",
                  width=12, command=self.cancelar).grid(row=0, column=2, padx=5)


    # FUNCIONES (MÉTODOS)

    def agregar_pedido(self):
        # Obtiene los datos ingresados en el formulario
        nombre = self.entry_nombre.get()
        producto = self.entry_producto.get()
        cantidad = self.entry_cantidad.get()

        # Validación: si algún campo está vacío, muestra error
        if nombre == "" or producto == "" or cantidad == "":
            messagebox.showerror("Error", "Llena todos los campos")
            return

        # Construye el texto del pedido y lo agrega a la lista
        pedido = f"{producto} x{cantidad} ({self.tamano.get()})"
        self.lista_pedidos.insert(tk.END, pedido)

        # Mensaje de confirmación
        messagebox.showinfo("Éxito", "Pedido agregado correctamente")

    def confirmar_compra(self):
        # Validación: si no hay pedidos en la lista, muestra error
        if self.lista_pedidos.size() == 0:
            messagebox.showerror("Error", "No hay pedidos")
            return

        # Ventana emergente con el resumen del pedido
        ventana = tk.Toplevel(self.root)
        ventana.title("Resumen del pedido")
        ventana.geometry("300x300")

        tk.Label(ventana, text="Resumen del pedido",
                 font=("Arial", 12, "bold")).pack(pady=10)

        # Muestra cada pedido agregado
        for i in self.lista_pedidos.get(0, tk.END):
            tk.Label(ventana, text=i).pack()

        # Subventana con información de la cafetería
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
        # Cierra la aplicación
        self.root.quit()


# EJECUCIÓN DEL PROGRAMA

root = tk.Tk()             # Se crea la ventana principal
app = CafeteriaApp(root)   # Se instancia la clase con la ventana
root.mainloop()            #
