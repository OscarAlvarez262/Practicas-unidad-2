from tkinter import *
from tkinter import messagebox
from validarrepaso import validar

class Principal():
    def __init__(self):
        # EN: Create the main window
        # ES: Crear la ventana principal
        self.ventana = Tk()
        # EN: Set the window size (width x height)
        # ES: Establecer el tamaño de la ventana (ancho x alto)
        self.ventana.geometry("400x200")
        # EN: Initialize an empty list to store input data
        # ES: Inicializar una lista vacía para almacenar los datos ingresados
        self.lista=[]
        # EN: Create an instance of the validation class
        # ES: Crear una instancia de la clase de validación
        self.valid = validar()

    def inicio(self):
        # EN: Add a label as the program title
        # ES: Agregar un label como título del programa
        Label(self.ventana, text="Programa de Python con TKInter").place(x=90,y=20)
        # EN: X is column, Y is row (positioning in the window)
        # ES: X es columna, Y es fila (posicionamiento en la ventana)
        Label(self.ventana,text="Escribe un dato").place(x=50,y=50)
        # EN: Create an entry widget to input data
        # ES: Crear un widget de entrada para escribir datos
        self.dato = Entry(self.ventana)
        self.dato.place(x=150,y=50,width=150)
        # EN: Create a button that calls the validation method
        # ES: Crear un botón que llama al método de validación
        Button(self.ventana,text="Validar",command=self.validarDatos).place(x=200,y=100,width=150)
        # EN: Label to show the list of data
        # ES: Label para mostrar la lista de datos
        self.mostrar = Label(self.ventana,text="Ejemplo")
        self.mostrar.place(x=20,y=150)

        # EN: Start the Tkinter event loop
        # ES: Iniciar el bucle de eventos de Tkinter
        self.ventana.mainloop()

    def validarDatos(self):
        # EN: Get the value from the entry widget
        # ES: Obtener el valor del widget de entrada
        val= self.dato.get()
        if val !="":
            # EN: Add value to the list
            # ES: Agregar el valor a la lista
            self.lista.append(val)
            # EN: Print the value for checking
            # ES: Imprimir el valor para revisión
            self.Revisar(val)
            # EN: Clear the entry widget
            # ES: Limpiar el widget de entrada
            self.dato.delete(0,END)
            # EN: Update the label to show the list of data
            # ES: Actualizar el label para mostrar la lista de datos
            self.mostrar.config(text=f'{self.lista}')
            # EN: Validate the value using the validation class
            # ES: Validar el valor usando la clase de validación
            #respuesta = self.valid.ValidarAscii(val)
            #respuesta = self.valid.ValidarConError(val)
            respuesta = self.valid.ValidarConString(val)
            # EN: Show a message box with the validation result
            # ES: Mostrar un mensaje con el resultado de la validación
            messagebox.showinfo("Validar datos", f'El dato es: {respuesta}')

        else:
            # EN: Show an error message if entry is empty
            # ES: Mostrar mensaje de error si la caja de texto está vacía
            messagebox.showerror("Error","Caja de texto esta vacia")

    def Revisar(self,v):
        # EN: Print the value in console (for debugging)
        # ES: Imprimir el valor en consola (para depuración)
        print(v)

if __name__=='__main__':
    # EN: Create an instance of Principal and start the GUI
    # ES: Crear una instancia de Principal y ejecutar la GUI
    app=Principal()
    app.inicio()
