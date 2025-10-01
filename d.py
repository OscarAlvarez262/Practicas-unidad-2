from tkinter import *
from tkinter import messagebox

class Ventana():
    def _init_(self):
        self.ven = Tk()
        self.ven.title('Organizador de 3 calificaiones')
        self.ven.geometry('700x350')
        self.inicio()
    
    def inicio(self):
        self.lista1 = []
        labeln = Label(self.ven, text='Cual es tu nombre').pack()
        self.nom = Entry(self.ven)
        self.nom.pack(pady=4)
        label1 = Label(self.ven, text='Ingresa una calificacion').pack()
        self.c1 = Entry(self.ven)
        self.c1.pack(pady=4)
        label2 = Label(self.ven,text='Ingresa otra calificacion').pack(pady=4)
        self.c2 = Entry(self.ven)
        self.c2.pack(pady=4)
        label3 = Label(self.ven,text='Ingresa otra calificacion').pack(pady=4)
        self.c3 = Entry(self.ven)
        self.c3.pack(pady=4)
        boton = Button(self.ven,text='Ordenar',command=self.ordenar).pack(pady=4)
        self.ven.mainloop()
    
    def ordenar(self):
        try:
            nom = self.nom.get()
            c1 = int(self.c1.get())
            c2 = int(self.c2.get())
            c3 = int(self.c3.get())
            if(c1 > c2):
                if(c1 > c3):
                    print(f'es mayor {c1}')
                    self.lista1.append(nom)
                    self.lista1.append(c1)
                    if(c2 > c3):
                        print(f'El del medio es {c2}')
                        print(f'El menor es {c3}')
                        self.lista1.append(c2)
                        self.lista1.append(c3)
                        lista2.append(self.lista1)
                        print(lista2)
                    else:
                        print(f'El del medio es {c3}')
                        print(f'El menor es {c2}')
                        self.lista1.append(c3)
                        self.lista1.append(c2)
                        lista2.append(self.lista1)
                        print(lista2)
                else:
                    print(f'El mayor es {c3}')
                    print(f'El medio es {c1}')
                    print(f'El menor es {c2}')
                    self.lista1.append(nom)
                    self.lista1.append(c3)
                    self.lista1.append(c1)
                    self.lista1.append(c2)
                    lista2.append(self.lista1)
                    print(lista2)
            else:
                if(c2 > c3):
                    print(f'El mayor es {c2}')
                    self.lista1.append(nom)
                    self.lista1.append(c2)
                    if(c1 > c3):
                        print(f'El del medio es {c1}')
                        print(f'El menor es {c3}')
                        self.lista1.append(c1)
                        self.lista1.append(c3)
                        lista2.append(self.lista1)
                        print(lista2)
                    else:
                        print(f'El del medio es {c3}')
                        print(f'El menor es {c1}')
                        self.lista1.append(c3)
                        self.lista1.append(c1)
                        lista2.append(self.lista1)
                        print(lista2)
                else:
                    print(f'El mayor es {c3}')
                    print(f'El medio es {c2}')
                    print(f'El menor es {c1}')
                    self.lista1.append(nom)
                    self.lista1.append(c3)
                    self.lista1.append(c2)
                    self.lista1.append(c1)
                    lista2.append(self.lista1)
                    print(lista2)
        except ValueError:
            messagebox.showerror('Error', 'Introduce valores')

lista2 = []
if __name__ == "__main__":
    app = Ventana()