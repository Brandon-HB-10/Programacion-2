from tkinter  import Tk, Label

root = Tk()

etiqueta = Label(text="!Hola mundo!", padx=10, pady=10,
                 bg="red", fg="blue")
#etiqueta.pack()
#etiqueta.pack(padx=10, pady=10)
etiqueta.pack(padx=10, ipadx=10, ipady=10)
root.mainloop()