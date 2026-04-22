from tkinter import Tk,  Label

root = Tk()
root.title("Gestor pack")
root.geometry("100x150")

etiqueta1 = Label(root,text="Etiqueta1")
etiqueta2 = Label(root,text="Etiqueta2")
etiqueta3 = Label(root,text="Etiqueta3")
etiqueta4 = Label(root,text="Etiqueta4")

etiqueta1.pack(padx=10,pady=5)
etiqueta2.pack(padx=10,pady=5)
etiqueta3.pack(padx=10,pady=5)
etiqueta4.pack(padx=10,pady=5)

root.mainloop()