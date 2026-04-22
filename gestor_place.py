from tkinter import *
root = Tk()
root.title("Gestor plece")
root.geometry("200x200")

etiqueta = Label(text="Etiqueta")
#tiqueta.place(x=100,y=100, anchor="center")
etiqueta.place(relx=0.5,rely=0.5, anchor="center")
#etiqueta.place_forget()
root.mainloop()