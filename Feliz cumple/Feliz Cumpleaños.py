from tkinter import *
from tkcalendar import DateEntry 
from tkinter.messagebox import *
from PIL import Image, ImageTk

root = Tk()
root.title("Feliz cumpleaños")#Titulo de la ventana
root.geometry("400x150")
root.configure(bg="beige")
datos_guardados = False # Creo una variable para validar si mis campos estan completos o no 

#Asignamos la primera accion que nos guarda los datos para el cumpleañero
def Accion_1():
    global datos_guardados
    datos_guardados = True
    resultado.config(text=f"Datos guardados correctamente:\n"
                          f"Nombre: {entrada_1.get()}\n"
                          f"Fecha: {entrada_2.get()}\n"
                          f"Dedicatoria: {entrada_3.get()}")
    resultado.grid(row=3, column=0, columnspan=3)
#Eliminamos los datos para limpieza y comenzar otra felicitacion etc.
def Accion_2():
    global datos_guardados
    datos_guardados = False
    entrada_1.delete(0, END)
    entrada_2.delete(0, END)
    entrada_3.delete(0, END)
    resultado.config(text="Datos eliminados correctamente")

#Enviamos un cuadro de felicitaciones modificado todo epico alv
def Accion_3():
    if entrada_1.get() == "" or entrada_3.get() == "":
        showwarning("Error", "Completa los campos primero")
        return
    
    if not datos_guardados:
        showwarning("Error", "Primero presiona Guardar Datos")
        return
#Creamos una ventana que se pueda modificar tanto los colores como las imagenes:)
    ventana = Toplevel(root)
    ventana.title("Feliz Cumpleaños 🎉")
    ventana.geometry("350x350")
    ventana.configure(bg="#00A3A3")
#Ponemos una imagen 
    from PIL import Image, ImageTk
    import os
    ruta = os.path.join(os.path.dirname(__file__), "messi.jpg")
    imagen = Image.open(ruta)
    imagen = imagen.resize((150,150))
    foto = ImageTk.PhotoImage(imagen)

    label_imagen = Label(ventana, image=foto, bg="#D3D3D3")
    label_imagen.image = foto
    label_imagen.pack(pady=10)
    
    Label(ventana,
          text=f"Nombre: {entrada_1.get()}\n\nDedicatoria:\n{entrada_3.get()}",
          bg="#0B9F9A",
          font=("Arial", 11)).pack(pady=10)
    
#Creamos cuadros de texto
entrada_1 = Entry(root,fg="black")
entrada_1.grid(row=0, column=1)

entrada_2 = DateEntry(root,fg="black")
entrada_2.grid(row=1, column=1)

entrada_3 = Entry(root,fg="black")
entrada_3.grid(row=2, column=1)

#asignamos una variable para ir modificando mis datos
resultado = Label(root, text="",bg="beige",fg="black")
resultado.grid(row=3, column=0, columnspan=3)

#Ceamos las etiquetas para Indicar los Datos
etiqueta1 = Label(root, text="Nombre",bg="#87CEEB",fg="white").grid(row=0, column=0)

etiqueta2 = Label(root, text="Fecha de Nacimiento",bg="#87CEEB",fg="white").grid(row=1, column=0)

etiqueta3 = Label(root, text="Dedicatoria",bg="#87CEEB",fg="white").grid(row=2, column=0)

#Creamos los Botones que ejecutaran cada accion
Boton_1 = Button(root,text="Guardar Datos",command=Accion_1,bg="#87CEEB",fg="white").grid(row=0,column=2)
Boton_2 = Button(root,text="Eliminar Datos",command=Accion_2,bg="#87CEEB",fg="white").grid(row=1,column=2)
Boton_3 = Button(root,text="Enviar DATOS",command=Accion_3,bg="#87CEEB",fg="white").grid(row=2,column=2)


root.mainloop()