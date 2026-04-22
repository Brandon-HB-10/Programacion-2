from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Cuadro de Dialogo con Respuesta")
root.iconbitmap('')

def muestra_ventana():
    respuesta=askquestion(title="Pregunta seria",message="¿Debería dejar el programa y salir?")
    if respuesta=="no":
        showinfo(title="¡A seguir programando!",message="Estupendo, eligió la respuesta correcta.")
    else:
        respuesta_retry=askretrycancel(title="Botón equivocado",message="Reintentar, para seguir programando.")
        if respuesta_retry:  # Retorna un valor booleano
            showinfo(title="¡A seguir programando!",message="Estupendo, eligió la respuesta correcta.")
        else:
             showinfo(title="Adiós...",message="Que tengas un buen día :)")

boton1=Button(root,text="Enviar",command=muestra_ventana, width=75).pack()
root.mainloop()