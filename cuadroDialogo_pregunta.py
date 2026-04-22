from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Título de la ventana principal")
root.iconbitmap('')

def muestra_ventana():
    #askquestion(title="Una pregunta",message="Deveria dejar el programa y salir?")
    
   #askyesno(title="Una pregunta",message="Deveria dejar el programa y salir?")#Retorna un booleano
   
    #askyesnocancel(title="Una pregunta",message="Deveria dejar el programa y salir?")
    
    askretrycancel(title="Una pregunta",
                 message="Deveria dejar el programa y salir?")
    
    
botton1= Button(root,text="Enviar",command=muestra_ventana
                ,width=75).pack()
root.mainloop()