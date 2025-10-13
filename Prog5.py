from tkinter import *                              # Importa todos los componentes del módulo tkinter
# Imports all components from the tkinter module

from tkinter import messagebox                      # Importa messagebox para mostrar alertas y errores
# Imports messagebox to show alert and error pop-ups


class principal():                                  # Define una clase llamada 'principal'
    # Defines a class called 'principal'
    
    def __init__(self):                             # Método constructor: se ejecuta al crear el objeto
        # Constructor method: runs when the object is created
        self.ven = Tk()                             # Crea la ventana principal
        # Creates the main window
        self.ven.title('Programa 5 con ventanas')   # Establece el título de la ventana
        # Sets the window title
        self.ven.geometry('600x250')                # Define el tamaño de la ventana (ancho x alto)
        # Sets the window size (width x height)
        self.lista = []                             # Crea una lista para guardar los promedios individuales
        # Creates a list to store individual averages
        self.inicio()                               # Llama al método inicio() para construir la interfaz
        # Calls the inicio() method to build the interface

    def sumar(self):                                # Método que suma los valores de la lista
        # Method that sums all the values in the list
        s = 0                                       # Inicializa la variable acumuladora
        # Initializes the sum accumulator
        for i in self.lista:                        # Recorre cada elemento de la lista
            # Loops through each element in the list
            s += i                                  # Suma cada valor a la variable acumuladora
            # Adds each value to the accumulator
        return s                                    # Retorna la suma total
        # Returns the total sum

    def promediar(self):                            # Método para calcular y mostrar el promedio
        # Method to calculate and display the average
        try:                                        # Bloque try para manejar errores de conversión
            # Try block to handle conversion errors
            a = float(self.n1.get())                # Convierte el valor del primer campo a número
            # Converts first entry value to float
            b = float(self.n2.get())                # Convierte el valor del segundo campo a número
            # Converts second entry value to float
            c = float(self.n3.get())                # Convierte el valor del tercer campo a número
            # Converts third entry value to float
            d = float(self.n4.get())                # Convierte el valor del cuarto campo a número
            # Converts fourth entry value to float
            
            pro = (a + b + c + d) / 4               # Calcula el promedio de los cuatro valores
            # Calculates the average of the four numbers
            self.l6.config(text=str(pro))           # Muestra el promedio en la etiqueta l6
            # Displays the average in label l6
            
            self.lista.append(pro)                  # Agrega el promedio a la lista general
            # Appends the average to the general list
            self.l7.config(text=str(self.lista))    # Muestra la lista actualizada en la interfaz
            # Updates and displays the list on the interface
            
            # Limpia los campos de entrada después del cálculo
            # Clears all entry fields after calculation
            self.n1.delete(0, END)
            self.n2.delete(0, END)
            self.n3.delete(0, END)
            self.n4.delete(0, END)
            
            suma = self.sumar()                     # Llama al método sumar() para obtener el total
            # Calls sumar() method to get total of averages
            p = suma / len(self.lista)              # Calcula el promedio general de todos los promedios
            # Calculates overall average of all averages
            self.l8.config(text=(f'Promedio general: {str(p)}'))  
            # Muestra el promedio general en la etiqueta l8
            # Displays the general average in label l8

        except ValueError:                          # Si ocurre un error al convertir (entrada no numérica)
            # If a conversion error occurs (non-numeric input)
            messagebox.showerror("Error", "Algún dato no es número")
            # Displays an error pop-up message
            # Limpia los campos para que el usuario vuelva a escribir
            # Clears entry fields so user can re-enter data
            self.n1.delete(0, END)
            self.n2.delete(0, END)
            self.n3.delete(0, END)
            self.n4.delete(0, END)

    def salir(self):                                # Método para cerrar la ventana
        # Method to close the window
        self.ven.destroy()                          # Destruye (cierra) la ventana principal
        # Destroys (closes) the main window

    def inicio(self):                               # Método que construye los componentes de la GUI
        # Method that builds the GUI components
        # Las coordenadas y corresponden a filas, x a columnas
        # y coordinates = rows, x coordinates = columns
        
        l1 = Label(self.ven, text="Escribe un número").place(y=10, x=20)
        # Label asking user to enter a number / Etiqueta para el primer número
        l2 = Label(self.ven, text="Escribe un número").place(y=50, x=20)
        l3 = Label(self.ven, text="Escribe un número").place(y=90, x=20)
        l4 = Label(self.ven, text="Escribe un número").place(y=130, x=20)
        
        self.n1 = Entry(self.ven)                   # Campo de entrada 1
        self.n1.place(y=10, x=140)
        self.n2 = Entry(self.ven)                   # Campo de entrada 2
        self.n2.place(y=50, x=140)
        self.n3 = Entry(self.ven)                   # Campo de entrada 3
        self.n3.place(y=90, x=140)
        self.n4 = Entry(self.ven)                   # Campo de entrada 4
        self.n4.place(y=130, x=140)
        
        l5 = Label(self.ven, text="Promedio").place(y=180, x=130)  
        # Etiqueta que muestra el resultado del promedio
        # Label to display the average result
        
        self.l6 = Label(self.ven, text="")          # Etiqueta vacía donde se mostrará el promedio
        self.l6.place(y=180, x=190)
        
        b1 = Button(self.ven, text="Promedio", command=self.promediar).place(y=50, x=300)
        # Botón que calcula el promedio / Button that calculates the average
        
        b2 = Button(self.ven, text="Salir", command=self.salir).place(y=90, x=300)
        # Botón para cerrar el programa / Button to exit the program
        
        self.l7 = Label(self.ven, text="[]")        # Etiqueta para mostrar la lista de promedios
        self.l7.place(y=130, x=300)
        
        self.l8 = Label(self.ven, text="Promedio general: 0.0")  
        # Etiqueta inicial del promedio general
        # Label showing the initial overall average
        self.l8.place(y=160, x=300)

        self.ven.mainloop()                         # Mantiene la ventana abierta (bucle principal)
        # Keeps the window open (main event loop)


if __name__ == '__main__':                          # Verifica si se ejecuta directamente el script
    # Checks if the script is being run directly
    app = principal()                               # Crea un objeto de la clase principal
    # Creates an instance of the 'principal' class
