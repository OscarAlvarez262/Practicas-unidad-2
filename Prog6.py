from tkinter import *                                # Importa todos los componentes del módulo tkinter
# Imports all components from the tkinter module

from tkinter import messagebox                        # Importa messagebox para mostrar mensajes emergentes
# Imports messagebox to show pop-up messages (info or error)


class Principal():                                   # Define una clase llamada 'Principal'
    # Defines a class called 'Principal'
    
    def __init__(self):                              # Método constructor: se ejecuta al crear el objeto
        # Constructor method: runs automatically when the object is created
        self.ven = Tk()                              # Crea la ventana principal (objeto Tk)
        # Creates the main window (Tk object)
        self.ven.title('Programa 6 con ventanas GRID') # Establece el título de la ventana
        # Sets the window title
        self.ven.geometry('450x350')                 # Define el tamaño de la ventana (ancho x alto)
        # Sets the window size (width x height)
        self.a = 0                                   # Variable para almacenar el primer número ingresado
        # Variable to store the first entered number
        self.b = 0                                   # Variable para almacenar el segundo número ingresado
        # Variable to store the second entered number
        self.lista = []                              # Lista donde se guardarán los números
        # List to store all numbers entered
        self.aux1 = 0                                # Variable auxiliar para encontrar el número mayor
        # Auxiliary variable to find the highest number
        self.aux2 = 0                                # Variable auxiliar para encontrar el número menor
        # Auxiliary variable to find the lowest number
        self.cont = 0                                # Contador usado en la función mayor()
        # Counter used in the 'mayor' (max) function

    def inicio(self):                                # Método que construye la interfaz gráfica
        # Method that builds the graphical interface
        l = Label(self.ven, text="Programa 9")       # Etiqueta del título principal
        # Main title label
        l.grid(row=1, column=2)                      # Coloca la etiqueta en la fila 1, columna 2
        # Places the label in row 1, column 2
        
        l2 = Label(self.ven, text="Escribe un número")
        l2.grid(row=3, column=1, padx=5, pady=5)     # Etiqueta para el primer número
        # Label for the first number input
        
        Label(self.ven, text="").grid(row=2, column=2) # Espacio vacío (separador visual)
        # Empty label used as a visual spacer
        
        self.n1 = Entry(self.ven)                    # Campo de entrada para el primer número
        # Entry field for the first number
        self.n1.grid(row=3, column=2)                # Lo coloca en la cuadrícula (fila 3, columna 2)
        # Places the entry field at row 3, column 2
        
        l3 = Label(self.ven, text="Escribe otro número")
        l3.grid(row=5, column=1, padx=5, pady=5)     # Etiqueta para el segundo número
        # Label for the second number input
        
        Label(self.ven, text="").grid(row=4, column=2) # Otro separador visual
        # Another visual spacer
        
        self.n2 = Entry(self.ven)                    # Campo de entrada para el segundo número
        # Entry field for the second number
        self.n2.grid(row=5, column=2)                # Lo coloca en la cuadrícula (fila 5, columna 2)
        # Places it at row 5, column 2
        
        b1 = Button(self.ven, text="Agregar", command=self.agregar)
        b1.grid(row=6, column=1)                     # Botón para agregar los números a la lista
        # Button to add numbers to the list
        
        b2 = Button(self.ven, text="Mayor", command=self.mayor)
        b2.grid(row=6, column=2)                     # Botón para calcular el número mayor
        # Button to find the highest number
        
        b3 = Button(self.ven, text="Menor", command=self.menor)
        b3.grid(row=6, column=3)                     # Botón para calcular el número menor
        # Button to find the lowest number
        
        b4 = Button(self.ven, text="Salir", command=self.salir)
        b4.grid(row=6, column=4, padx=40)            # Botón para cerrar el programa
        # Button to close the program
        
        self.listaelemntos = Label(self.ven, text="")# Etiqueta que mostrará la lista en pantalla
        # Label to display the list of numbers
        self.listaelemntos.grid(row=8, column=2)
        
        # Listbox para mostrar los números agregados visualmente
        # Listbox to visually display added numbers
        self.listview = Listbox(self.ven, height=10, width=15, bg='black',
                                activestyle="dotbox", fg="white")
        self.listview.grid(row=3, column=4)
        
        self.ven.mainloop()                          # Inicia el bucle principal de la ventana
        # Starts the main event loop (keeps the window open)

    def mayor(self):                                 # Método para obtener el número mayor de la lista
        # Method to find the largest number in the list
        if len(self.lista) > 0:                      # Verifica que la lista no esté vacía
            # Checks if the list is not empty
            if self.aux1 < self.lista[self.cont]:    # Compara el valor actual con el elemento de la lista
                # Compares current max value with the list element
                self.aux1 = self.lista[self.cont]    # Actualiza el valor máximo
                # Updates the maximum value
            self.cont += 1                           # Incrementa el contador
            # Increments the counter
            if len(self.lista) - 1 <= self.cont:     # Si se llegó al final de la lista
                # If we reached the end of the list
                messagebox.showinfo('Validación', f'El mayor es {self.aux1}')
                # Displays a message showing the maximum value
            else:
                return self.mayor()                  # Llama recursivamente hasta terminar
                # Recursively calls itself until done
        else: 
            print("Lista vacía")                     # Mensaje en consola si no hay datos
            # Console message if the list is empty
            messagebox.showerror("Error", "La lista está vacía")
            # Shows an error message if list is empty

    def menor(self):                                 # Método para obtener el número menor de la lista
        # Method to find the smallest number in the list
        if len(self.lista) > 0:                      # Verifica si la lista tiene elementos
            # Checks if the list contains elements
            for i in self.lista:                     # Recorre todos los elementos de la lista
                # Iterates through all list elements
                if self.aux2 > i:                    # Si encuentra un valor menor, lo guarda
                    # If a smaller value is found, stores it
                    self.aux2 = i
            messagebox.showinfo('Validación', f'El menor es {self.aux2}')  
            # Muestra el número menor en pantalla
            # Displays the smallest number found
            self.cont = 0                            # Reinicia el contador
            # Resets the counter
        else:
            print("Lista vacía")                     # Mensaje en consola si la lista está vacía
            # Console message if list is empty
            messagebox.showerror("Error", "La lista está vacía")      
            # Shows an error pop-up if list is empty

    def agregar(self):                               # Método para agregar los números a la lista
        # Method to add numbers to the list
        try:
            self.a = int(self.n1.get())              # Obtiene y convierte el primer número
            # Gets and converts the first number
            self.lista.append(self.a)                # Lo agrega a la lista
            # Appends it to the list
            self.listview.insert(self.listview.size() + 1, self.a)
            # Lo muestra en el Listbox visual
            # Inserts it into the Listbox display
            self.n1.delete(0, END)                   # Limpia el campo 1
            # Clears first entry field

            self.b = int(self.n2.get())              # Obtiene y convierte el segundo número
            # Gets and converts the second number
            self.lista.append(self.b)                # Lo agrega a la lista
            # Appends it to the list
            self.listview.insert(self.listview.size() + 1, self.b)
            # Lo muestra en el Listbox visual
            # Inserts it into the Listbox display
            self.n2.delete(0, END)                   # Limpia el campo 2
            # Clears second entry field
            
            print(self.lista)                        # Muestra la lista en consola
            # Prints the list in the console
            self.listaelemntos.config(text=(f'{self.lista}'))  
            # Actualiza la etiqueta con la lista
            # Updates the label showing the list
            
            self.aux2 = self.lista[0]                # Inicializa el menor con el primer elemento
            # Initializes the minimum value with the first element

        except ValueError:                           # Si ocurre un error de conversión (no es número)
            # If conversion fails (non-numeric input)
            messagebox.showerror("Error", "Algún dato no es número")
            # Shows an error message pop-up

    def salir(self):                                 # Método para cerrar la ventana
        # Method to close the window
        self.ven.destroy()                           # Cierra la ventana principal
        # Destroys the main window and exits program


if __name__ == "__main__":                           # Comprueba si el script se ejecuta directamente
    # Checks if the script is being run directly
    app = Principal()                                # Crea una instancia de la clase Principal
    # Creates an instance of the Principal class
    app.inicio()                                     # Llama al método inicio() para iniciar la ventana
    # Calls the inicio() method to start the GUI
