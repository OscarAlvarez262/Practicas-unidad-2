from tkinter import *
from tkinter import messagebox

class ventana():
    def __init__(self):
        self.ven = Tk()#objeto
        self.ven.title('Programa 1 con ventanas')# titulo
        self.ven.geometry('400x200')# tamaño
        self.inicio()

    def inicio(self):
        Label(self.ven,text='Usuario').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.us = Entry(self.ven)# Entry se usa para las cajas de texto
        self.us.pack(pady=3)
        Label(self.ven,text='Password').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.pas = Entry(self.ven)# Entry se usa para las cajas de texto
        self.pas.pack(pady=3)
        boton = Button(self.ven,text='Aceptar',command=self.revisar).pack(pady=5)#Definir un boton, asgnado a
        #la ventana, con texto y un comando asignado
        self.ven.mainloop()

    def revisar(self):
        try:
            U = str(self.us.get())
            P = str(self.pas.get())
            if U =='admin' and P =='12345':
                messagebox.showinfo('Validacion','Usuario y contraseña correctos')
            else:
                messagebox.showerror('Error',' Credenciales incorrectas')
        except ValueError:
            messagebox.showerror('Error', 'Introduce datos')


if __name__=='__main__':
    app=ventana()