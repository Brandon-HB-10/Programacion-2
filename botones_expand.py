import tkinter as tk

root = tk.Tk()
root.title("Ejemplo pack Expand")
root.geometry("300x200")

#Boton 1 : Se expande y rellena al espacio
bton1 = tk.Button(root,text="Expandir (BOTH)", bg="lightblue")
bton1.pack(expand=True, fill=tk.BOTH, padx=10,pady=10)

#Boton 2 : SOlo se expande horizontalmente 
bton2 = tk.Button(root,text="Expandir (X)", bg="lightgreen")
bton2.pack(expand=True, fill=tk.X, padx=10,pady=10)

root.mainloop()