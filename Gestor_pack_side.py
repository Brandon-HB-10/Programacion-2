from tkinter import Tk,  Label, TOP, BOTTOM, LEFT, RIGHT
root = Tk()

root.title("Gestor pack")
root.geometry("200x200")
root.title("Gestor pack con side")

etiqueta1 = Label(root,text="Norte")
etiqueta2 = Label(root,text="Sur")
etiqueta3 = Label(root,text="Este")
etiqueta4 = Label(root,text="Oeste")

etiqueta1.pack(side=TOP, padx=10)
etiqueta2.pack(side=BOTTOM, padx=10)
etiqueta3.pack(side=LEFT, padx=10)
etiqueta4.pack(side=RIGHT, padx=10)
root.mainloop()