import tkinter as tk
from tkinter import ttk

def mostrar_seleccion():
    """Imprime el estado de los widgets en la consola."""
    print(f"------Selecciones------")
    print(f"radio Boton(panel1): {radio_var.get()}")
    print(f"casillaVer 1 (Panel 1): {check1_var.get()}")
    print(f"casillaVer 2 (Panel 2): {check2_var.get()}")
    print(f"casillaVer 3 (Panel 2): {check3_var.get()}")
    
#Configuracion de la ventana principal
root = tk.Tk()
root.title("Programa de 3 paneles")
root.geometry("700x250")

#Variables de control
radio_var = tk.StringVar(value="Opcion 1")
check1_var = tk.BooleanVar()
check2_var = tk.BooleanVar()
check3_var = tk.BooleanVar()

#estilo
Style = ttk.Style()
Style.configure("panel.Tframe", padding=10, relief="raised")
Style.configure("TLabel", font=("arial",10))

# Panel 1: Botones de Radio
panel1=ttk.LabelFrame(root,text="Panel 1, Boton de Radio",padding=10)
panel1.pack(side="left",fill="both",expand=True,padx=10,pady=10)

ttk.Label(panel1,text="Selecciona una opción:").pack(anchor="w",pady=5)

br1=ttk.Radiobutton(panel1,text="Opción 1",variable=radio_var,value="Opción 1")
br1.pack(anchor="w",pady=5)

br2=ttk.Radiobutton(panel1,text="Opción 2",variable=radio_var,value="Opción 2")
br2.pack(anchor="w",pady=5)

#Panel 2: Casillas de verificacion
panel2=ttk.LabelFrame(root,text="Panel 2. Casillas Verificación",padding=10)
panel2.pack(side="left",fill="both",expand=True,padx=10,pady=10)

ttk.Label(panel2,text="Selecciona tus intereses:").pack(anchor="w",pady=5)

cv1=ttk.Checkbutton(panel2,text="Programación",variable=check1_var)
cv1.pack(anchor="w",pady=5)

cv2=ttk.Checkbutton(panel2,text="Diseño",variable=check2_var)
cv2.pack(anchor="w",pady=5)

# Panel 3: Etiquetas y Botones
panel3=ttk.LabelFrame(root,text="Panel Botón",padding=10)
panel3.pack(side="left",fill="both",expand=True,padx=10,pady=10)

label_info=ttk.Label(panel3,text="Información final:",font=("Courier",10,"italic"))
label_info.pack(pady=5)

# Una casilla extra en el panel 3
cv3=ttk.Checkbutton(panel3,text="Confirmar",variable=check3_var)
cv3.pack(pady=10)

btn_accion=ttk.Button(panel3,text="Imprimir Selección",command=mostrar_seleccion)
btn_accion.pack(pady=10)

root.mainloop()