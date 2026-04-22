import tkinter as tk
from tkinter import filedialog
def abrir_archivo():
    #para filtro tipos de archivo
    tipos = [('todos lo archivos',',')]
    #abrir dialogo
    ruta_archivo =filedialog.askopenfilename(title="seleccionar archivo",filetypes=tipos)
    if ruta_archivo:
        print(f"Archivo seleccionado:{ruta_archivo}")
    else:
        print("no se selecciono ningun archivo")
    
root =tk.Tk()
root.withdraw()#oculta

abrir_archivo()