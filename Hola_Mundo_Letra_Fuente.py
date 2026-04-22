from tkinter  import Tk, Label

root = Tk()

etiqueta = Label(text="!Hola mundo!", bg="red", fg="blue",
                 font=("Times New Roman ", "28","bold italic"))

etiqueta.pack(padx=10, ipadx=10, ipady=10)
root.mainloop()