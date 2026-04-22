import tkinter as tk
from tkinter import ttk

class ListaDesplegable:
    def __init__(self):
        self.root=tk.Tk()
        self.root.title("Clase Lista Desplegable -Combobox-")
        self.root.geometry("360x200")

        self.etiq = ttk.Label(self.root, text= "Selecciona un lenguaje: ",
                               font=("Arial",10))
        self.etiq.pack(pady=10)

        #Lista de lenguajes
        self.lenguajes = ["Python", "JavaScript", "Java",
                           "Go", "C++", "Rust"]
        
        #stare = 'readonly' impide que el usuario escriba texto
        self.list_des=ttk.Combobox(self.root, values=self.lenguajes, 
                                   state="readonly")
        self.list_des.current(0) #Selección por defecto (indice 0)
        self.list_des.pack(pady=10)

        #vincular el evento de selección
        self.list_des.bind("<<ComboboxSelected>>", self.al_seleccionar)

        self.etiq_resul=ttk.Label(self.root, text="",
                                  font=("Arial", 10, "bold"))
        self.etiq_resul.pack(pady=20)
        self.root.mainloop()

    def al_seleccionar(self, event):
        """Manejador de eventos al seleccionar una opción"""
        valor_seleccionado=self.list_des.get() #obtener el valor
        self.etiq_resul.config(text=
                               f"Seleccionaste: {valor_seleccionado}")
        print(f"Has seleccionado: {valor_seleccionado}")

def main():
    ventana=ListaDesplegable()

if __name__ == "__main__":
    main()