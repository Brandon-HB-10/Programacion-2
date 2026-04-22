from tkinter import * 

root = Tk()

def click_boton():
    texto = Label(root, text= " No vuelvas a presionar el boton!").grid(row=1,column=3)

boton1 = Button(root,text="No presiones el boton",bg="yellow", padx=100,pady=25,command=click_boton).grid(row=1,column=2)

root.mainloop()