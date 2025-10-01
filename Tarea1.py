from tkinter import *
from tkinter import messagebox

class inicio():
    def __init__(self):
        self.ven = Tk()#objeto
        self.ven.title('Tarea con ventanas')# titulo
        self.ven.geometry('300x300')# tamaño 
        self.ventana()   

        
    def ventana(self):
        Label(self.ven,text='Nombre alumno').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.nom = Entry(self.ven)# Entry se usa para las cajas de texto
        self.nom.pack(pady=3)
        Label(self.ven,text='Calificacion 1').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.c1 = Entry(self.ven)# Entry se usa para las cajas de texto
        self.c1.pack(pady=3)
        Label(self.ven,text='Calificacion 2').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.c2 = Entry(self.ven)# Entry se usa para las cajas de texto
        self.c2.pack(pady=3)
        Label(self.ven,text='Calificacion 3').pack(pady=10)#definir etiqueta en la ventana con el texto
        self.c3 = Entry(self.ven)# Entry se usa para las cajas de texto
        self.c3.pack(pady=3)
        boton = Button(self.ven,text='Guardar',command=self.revisar).pack(pady=5)#Definir un boton, asignado a la ventana, con texto y un comando asignado
        self.ven.mainloop()
    def revisar(self):
        lista1=[]
        nom = str(self.nom.get())
        c1= int(self.c1.get())
        c2= int(self.c2.get())
        c3= int(self.c3.get())
        if (c1 > c2):
            if (c1>c3):
                messagebox.showinfo('informacion',f'el mayor es{c1}')
                lista1.append(nom)
                lista1.append(c1)
                if (c2>c3):
                    messagebox.showinfo('Informacion',f'el de en medio es {c2}')
                    messagebox.showinfo('Informacion',f'es el menor {c3}')
                    lista1.append(c2)
                    lista1.append(c3)
                    lista.append(lista1)
                else:
                    messagebox.showinfo('Informacion',f'el de en medio es{c3}')
                    messagebox.showinfo('Informacion',f'es el menor {c2}')
                    lista1.append(c3)
                    lista1.append(c2)
                    lista.append(lista1)
            else:
                messagebox.showinfo('Informacion',f'el de en medio es{c1}')
                messagebox.showinfo('informacion',f'el mayor es{c3}')
                messagebox.showinfo('Informacion',f'es el menor {c2}')
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c1)
                lista1.append(c2)
                lista.append(lista1)
        else:
            if (c2>c3):
                messagebox.showinfo('informacion',f'el mayor es{c2}')
                lista1.append(nom)
                lista1.append(c2)
                if (c1>c3):
                    messagebox.showinfo('Informacion',f'el de en medio es{c1}')
                    messagebox.showinfo('Informacion',f'es el menor {c3}')
                    lista1.append(c1)
                    lista1.append(c3)
                    lista.append(lista1)
                else:
                    messagebox.showinfo('Informacion',f'el de en medio es{c3}')
                    messagebox.showinfo('Informacion',f'es el menor {c1}')
                    lista1.append(c3)
                    lista1.append(c1)
                    lista.append(lista1)
            else:          
                messagebox.showinfo('Informacion',f'el de en medio es{c2}')
                messagebox.showinfo('informacion',f'el mayor es{c3}')
                messagebox.showinfo('Informacion',f'es el menor {c1}')
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c2)
                lista1.append(c1)
                lista.append(lista1)
        resp=messagebox.askyesno('Informacion','deseas agregar otro alumno')
        if resp:
            pass
        else:
            messagebox.showinfo('Informacion',lista)
            exit

lista=[]
if __name__=="__main__":
    app=inicio()
