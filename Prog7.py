from tkinter import *                               # Importa todos los componentes del módulo tkinter
# Imports all components from the tkinter module

from tkinter import messagebox                       # Importa messagebox para mostrar mensajes emergentes
# Imports messagebox to show pop-up dialogs (info or error)

import random                                        # Importa el módulo random para generar números aleatorios
# Imports the random module to generate random numbers


class Principal():                                  # Define una clase llamada 'Principal'
    # Defines a class called 'Principal'
    
    def __init__(self):                             # Método constructor: se ejecuta al crear el objeto
        # Constructor method: runs automatically when the object is created
        self.ven = Tk()                             # Crea la ventana principal (objeto Tk)
        # Creates the main window (Tk object)
        self.ven.title('Programa 7 con ventanas')   # Establece el título de la ventana
        # Sets the window title
        self.ven.geometry('550x250')                # Define el tamaño de la ventana (ancho x alto)
        # Sets the window size (width x height)
        self.a = 0                                  # Variable para el primer número (no usada aquí)
        # Variable for the first number (not used here)
        self.b = 0                                  # Variable para el segundo número (no usada aquí)
        # Variable for the second number (not used here)
        self.lista = []                             # Lista para almacenar los números generados
        # List to store the generated numbers
        self.aux1 = 0                               # Variable auxiliar para encontrar el número mayor
        # Auxiliary variable to find the highest number
        self.aux2 = 0                               # Variable auxiliar para encontrar el número menor
        # Auxiliary variable to find the lowest number
        self.cont = 0                               # Contador usado en la función mayor()
        # Counter used in the 'mayor' function

    def inicio(self):                               # Método que construye la interfaz gráfica
        # Method that builds the graphical interface
        l = Label(self.ven, text="Programa 9")      # Etiqueta principal con el nombre del programa
        # Main title label
        l.place(x=150, y=20)                        # Posiciona la etiqueta usando coordenadas absolutas
        # Places the label using absolute coordinates

        l2 = Label(self.ven, text="Escribe un número")  
        l2.place(x=100, y=50)                       # Etiqueta para el primer campo
        # Label for first entry field
        self.n1 = Entry(self.ven)                   # Campo de texto (no se usa en esta versión)
        # Entry field (not used in this version)
        self.n1.place(x=100, y=75)                  # Posiciona el campo en la ventana
        # Places the entry field in the window

        l3 = Label(self.ven, text="Escribe otro número")  
        l3.place(x=250, y=50)                       # Etiqueta para el segundo campo (solo visual)
        # Label for the second entry (only visual)
        self.n2 = Entry(self.ven)                   # Campo de texto (no se usa en esta versión)
        # Entry field (not used in this version)
        self.n2.place(x=250, y=75)

        b1 = Button(self.ven, text="Agregar", command=self.agregar)
        b1.place(x=100, y=110)                      # Botón para agregar un número aleatorio
        # Button to add a random number

        b2 = Button(self.ven, text="Mayor", command=self.mayor)
        b2.place(x=180, y=110)                      # Botón para obtener el número mayor
        # Button to find the highest number

        b3 = Button(self.ven, text="Menor", command=self.menor)
        b3.place(x=260, y=110)                      # Botón para obtener el número menor
        # Button to find the lowest number

        b4 = Button(self.ven, text="Salir", command=self.salir)
        b4.place(x=320, y=110)                      # Botón para cerrar la aplicación
        # Button to exit the application

        self.listaelemntos = Label(self.ven, text="")  
        # Etiqueta para mostrar la lista completa de números
        # Label to display the full list of numbers
        self.listaelemntos.place(x=225, y=150, width=100)

        # Listbox para mostrar los números agregados en pantalla
        # Listbox to visually display all added numbers
        self.listview = Listbox(self.ven, height=10, width=15, bg='black',
                                activestyle="dotbox", fg="white")
        self.listview.place(x=410, y=20)

        self.ven.mainloop()                         # Inicia el bucle principal de la ventana
        # Starts the main event loop (keeps window open)

    def mayor(self):                                # Método para encontrar el número mayor en la lista
        # Method to find the highest number in the list
        if len(self.lista) > 0:                     # Verifica que la lista no esté vacía
            # Checks if the list is not empty
            if self.aux1 < self.lista[self.cont]:   # Compara el valor actual con el elemento actual
                # Compares current highest value with the current list element
                self.aux1 = self.lista[self.cont]   # Si es mayor, actualiza el valor máximo
                # If greater, updates the maximum value
            self.cont += 1                          # Aumenta el contador
            # Increments the counter
            if len(self.lista) - 1 <= self.cont:    # Si se llegó al final de la lista
                # If we reached the end of the list
                messagebox.showinfo('Validación', f'El mayor es {self.aux1}')
                # Shows a message displaying the highest number
            else:
                return self.mayor()                 # Llama recursivamente para seguir comparando
                # Calls itself recursively to continue comparing
        else: 
            print("Lista vacía")                    # Mensaje en consola si la lista está vacía
            # Console message if the list is empty
            messagebox.showerror("Error", "La lista está vacía")
            # Displays an error pop-up message

    def menor(self):                                # Método para encontrar el número menor
        # Method to find the lowest number
        if len(self.lista) > 0:                     # Verifica si hay elementos en la lista
            # Checks if list contains elements
            for i in self.lista:                    # Recorre los elementos de la lista
                # Loops through list elements
                if self.aux2 > i:                   # Si encuentra un número más pequeño, lo actualiza
                    # If a smaller number is found, updates it
                    self.aux2 = i
            messagebox.showinfo('Validación', f'El menor es {self.aux2}')  
            # Muestra el número menor en una ventana de información
            # Displays the smallest number in an info dialog
            self.cont = 0                           # Reinicia el contador
            # Resets the counter
        else:
            print("Lista vacía")                    # Mensaje en consola si la lista está vacía
            # Console message if list is empty
            messagebox.showerror("Error", "La lista está vacía")
            # Displays an error message if list is empty

    def agregar(self):                              # Método para agregar un número aleatorio a la lista
        # Method to add a random number to the list
        try:
            valor = random.randint(1, 100)          # Genera un número aleatorio entre 1 y 100
            # Generates a random integer between 1 and 100
            self.lista.append(valor)                # Agrega el número a la lista
            # Appends the number to the list
            self.listview.insert(self.listview.size() + 1, valor)
            # Lo muestra visualmente en el Listbox
            # Displays it in the Listbox
            print(self.lista)                       # Imprime la lista en la consola
            # Prints the current list in the console
            self.listaelemntos.config(text=(f'{self.lista}'))
            # Actualiza la etiqueta con el contenido actual de la lista
            # Updates the label with the current list content
            self.aux2 = self.lista[0]               # Establece el primer valor como base del "menor"
            # Sets the first value as the initial minimum
        except ValueError:                          # Si ocurre un error (no debería en este caso)
            # If an error occurs (shouldn't happen here)
            messagebox.showerror("Error", "Algún dato no es número")
            # Displays a general input error pop-up message

    def salir(self):                                # Método para cerrar la ventana
        # Method to close the window
        self.ven.destroy()                          # Cierra la ventana principal
        # Destroys the main window and exits program


if __name__ == "__main__":                          # Verifica si se ejecuta directamente este archivo
    # Checks if this script is being run directly
    app = Principal()                               # Crea una instancia de la clase Principal
    # Creates an instance of the Principal class
    app.inicio()                                    # Llama al método inicio() para ejecutar la GUI
    # Calls the inicio() method to start the GUI
