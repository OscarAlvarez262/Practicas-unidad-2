# Hacer un programa que mediante una ventana de tkinter realice lo siguiente:
# 1.- la ventana debe contener 3 cajas de texto y dos botones.
# 2.- el programa validara que la primer caja de texto solo permita letras
# minusculas, en la segunda caja solo letras mayusculas y en la tercer caja
# numeros. dicha validacion lo realizara el primer boton, si algun dato es 
# incorrecto mostrara un mensaje de error y se borrara esa caja de texto
# 3.- unicamente cuando las 3 cajas de texto tengan texto y esten validada 
# se concatenaran y se agregaran a una lista visual (listbox) y en una
#etiqueta se mostrara el numero de elementos de la lista

from tkinter import *
from tkinter import messagebox
from Validacion import validacionexamen  # EN: Import validation class / ES: Importar la clase de validación

class Programa:
    def __init__(self):
        # EN: Create the main window / ES: Crear la ventana principal
        self.ventana = Tk()
        self.ventana.geometry("500x200")   # EN: Set window size / ES: Establecer tamaño de ventana
        self.lista=[]                     # EN: List to store data / ES: Lista para almacenar datos
        self.con =0                       # EN: Counter of stored elements / ES: Contador de elementos almacenados
        self.bandera = False              # EN: Flag to control validation / ES: Bandera para controlar la validación
        self.valid = validacionexamen()   # EN: Validation object / ES: Objeto de validación
    
    def inicio(self):
        # EN: Labels for titles and field names / ES: Etiquetas para títulos y nombres de campos
        Label(self.ventana, text="Pre Examen").place(x=200,y=10)
        Label(self.ventana, text="Minusculas").place(x=50,y=50)
        Label(self.ventana, text="Mayusculas").place(x=150,y=50)
        Label(self.ventana, text="Numeros").place(x=250,y=50)
        
        # EN: Text boxes / ES: Cajas de texto
        self.minu=Entry(self.ventana)
        self.minu.place(x=50,y=70,width=80)
        self.mayu=Entry(self.ventana)
        self.mayu.place(x=150,y=70,width=80)
        self.nume=Entry(self.ventana)
        self.nume.place(x=250,y=70,width=80)
        
        # EN: Buttons to validate and add / ES: Botones para validar y agregar
        self.b1= Button(self.ventana,text="Validar",command=self.validar)
        self.b1.place(x=50,y=150,width=100)
        self.b2= Button(self.ventana,text="Agregar",command=self.agregar)
        self.b2.place(x=170,y=150,width=100)
        
        # EN: Label that shows the number of stored elements / ES: Etiqueta que muestra la cantidad de elementos almacenados
        self.contador=Label(self.ventana, text="Datos almacenado en lista: 0")
        self.contador.place(x=150,y=100)
        
        # EN: Listbox to display the stored elements / ES: Listbox para mostrar los elementos almacenados
        self.listview = Listbox(self.ventana, height=10, width=15, bg='grey',
                                activestyle="dotbox", fg="Black")
        self.listview.place(x=350, y=20)

        # EN: Keep the window open / ES: Mantener la ventana abierta
        self.ventana.mainloop()

    def validar(self):
        # EN: Get values from the Entry fields / ES: Obtener valores de las cajas de texto
        self.mi = self.minu.get()
        self.ma = self.mayu.get()
        self.nu = self.nume.get()
        
        # EN: Check for empty fields / ES: Verificar si hay campos vacíos
        if self.mi=="" or self.ma=="" or self.nu=="":
            messagebox.showerror("Error","Falta un dato")
        else:
            # EN: Validate uppercase / ES: Validar mayúsculas
            if self.valid.validarMa(self.ma)==False:
                messagebox.showerror("Error","No son letras mayusculas")
                self.mayu.delete(0,END)
            # EN: Validate lowercase / ES: Validar minúsculas
            if self.valid.validarMi(self.mi)==False:
                messagebox.showerror("Error","No son letras minusculas")
                self.minu.delete(0,END)
            # EN: Validate numbers / ES: Validar números
            if self.valid.validarnu(self.nu)==False:
                messagebox.showerror("Error","No son numeros ")
                self.nume.delete(0,END)                
            # EN: If all validations are correct / ES: Si todas las validaciones son correctas
            if (self.valid.validarMa(self.ma)==True) and(self.valid.validarMi(self.mi)==True)and(self.valid.validarnu(self.nu)==True):
                messagebox.showinfo("Info","Campos validados")
                self.bandera = True

    def agregar(self):
        # EN: Only add if the fields are validated / ES: Solo agregar si los campos están validados
        if self.bandera == True:            
            valor =str(self.mi)+str(self.ma)+str(self.nu)
            # EN: Insert value into the listbox / ES: Insertar el valor en el listbox
            self.listview.insert(self.listview.size() + 1, valor)
            self.con += 1
            # EN: Update counter label / ES: Actualizar la etiqueta del contador
            self.contador.config(text=f'Datos almacenado en lista: {self.con}')
            self.bandera= False
            # EN: Clear the text boxes / ES: Limpiar las cajas de texto
            self.mayu.delete(0,END)
            self.nume.delete(0,END)
            self.minu.delete(0,END)
        else:
            # EN: Error if fields are not validated / ES: Error si los campos no están validados
            messagebox.showerror("Error","No esta validado")

# EN: Program entry point / ES: Punto de entrada del programa
if __name__=="__main__":
    app= Programa()
    app.inicio()
