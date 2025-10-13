from tkinter import *
from tkinter import messagebox
import random

class Principal():
    def __init__(self):
        self.ven = Tk()#objeto
        self.ven.title('Programa 7 con ventanas ')# titulo
        self.ven.geometry('550x250')# tamaño
        self.a=0
        self.b=0
        self.lista=[]
        self.aux1=0
        self.aux2=0
        self.cont =0

    def inicio(self):
        l=Label(self.ven, text="Programa 9")
        l.place(x=150,y=20)
        l2=Label(self.ven, text="Escribe un numero")
        l2.place(x=100,y=50)
        self.n1 = Entry(self.ven)
        self.n1.place(x=100,y=75)
        l3=Label(self.ven, text="Escribe otro numero")
        l3.place(x=250,y=50)
        self.n2 = Entry(self.ven)
        self.n2.place(x=250,y=75)
        b1 = Button(self.ven,text="Agregar",command=self.agregar)
        b1.place(x=100,y=110)
        b2 = Button(self.ven,text="Mayor",command=self.mayor)
        b2.place(x=180,y=110)
        b3 = Button(self.ven,text="Menor",command=self.menor)
        b3.place(x=260,y=110)
        b4 = Button(self.ven,text="Salir", command=self.salir)
        b4.place(x=320,y=110)
        self.listaelemntos= Label(self.ven,text="")
        self.listaelemntos.place(x=225,y=150,width=100)
        self.listview = Listbox(self.ven,height=10,
                                width=15,bg='black',
                                activestyle="dotbox",fg="white")
        self.listview.place(x=410,y=20)
        self.ven.mainloop()

    def mayor(self):
        if len(self.lista)>0:
        #for i in self.lista:
            if self.aux1 < self.lista[self.cont]:
                self.aux1= self.lista[self.cont]
            self.cont +=1
            if len(self.lista)-1 <= self.cont:
                messagebox.showinfo('Validacion',f'el mayor es {self.aux1}')
            else:
                return self.mayor()
        else: 
            print("Lista vacia")
            messagebox.showerror("Error","La lista esta vacia")


    def menor(self):
        if len(self.lista)> 0:
            for i in self.lista:
                if self.aux2 > i:
                    self.aux2= i
            messagebox.showinfo('Validacion',f'el menor es {self.aux2}')  
            self.cont=0
        else:
            print("Lista vacia")
            messagebox.showerror("Error","La lista esta vacia")     

    def agregar(self):
        try:
            #self.a= int(self.n1.get())
            valor = random.randint(1,100)
            self.lista.append(valor)
            self.listview.insert(self.listview.size()+1,valor)
            #self.n1.delete(0,END)
            #self.b= int(self.n2.get())
            #self.lista.append(random.randint(1,100))
            #self.listview.insert(self.listview.size()+1,self.b)
            #self.n2.delete(0,END)
            print(self.lista)
            self.listaelemntos.config(text=(f'{(self.lista)}'))
            self.aux2 = self.lista[0]
            


        except ValueError:
            messagebox.showerror("Error","Algun dato no es numero")
            

    def salir(self):
        self.ven.destroy()

if __name__=="__main__":
    app=Principal()
    app.inicio()