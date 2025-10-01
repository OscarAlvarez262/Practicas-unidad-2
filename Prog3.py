from tkinter import *
from tkinter import messagebox


def ventana():
    def revisar():
        try:
            U = str(us.get())
            P = str(pas.get())
            if U =='admin' and P =='12345':
                messagebox.showinfo('Validacion','Usuario y contraseña correctos')
            else:
                messagebox.showerror('Error',' Credenciales incorrectas')
        except ValueError:
            messagebox.showerror('Error', 'Introduce datos')
    ven = Tk()#objeto
    ven.title('Programa 1 con ventanas')# titulo
    ven.geometry('400x200')# tamaño
    Label(ven,text='Usuario').pack(pady=10)#definir etiqueta en la ventana con el texto
    us = Entry(ven)# Entry se usa para las cajas de texto
    us.pack(pady=3)
    Label(ven,text='Password').pack(pady=10)#definir etiqueta en la ventana con el texto
    pas = Entry(ven)# Entry se usa para las cajas de texto
    pas.pack(pady=3)
    boton = Button(ven,text='Aceptar',command=revisar).pack(pady=5)#Definir un boton, asgnado a
    #la ventana, con texto y un comando asignado
    ven.mainloop()





if __name__=='__main__':
    ventana()