from tkinter import *               # Importa todos los elementos del módulo tkinter
# Imports all widgets and functions from the tkinter module

from tkinter import messagebox      # Importa messagebox para mostrar mensajes de alerta
# Imports messagebox to show alert or error pop-up messages


class Ventana():                    # Define una clase llamada Ventana
    # Defines a class called Ventana
    
    def __init__(self):             # Constructor de la clase (se ejecuta al crear un objeto)
        # Class constructor (runs when an object is created)
        self.ven = Tk()             # Crea la ventana principal
        # Creates the main window
        self.ven.title('Organizador de 3 calificaciones')  
        # Sets the window title / Establece el título de la ventana
        self.ven.geometry('700x350')  
        # Define el tamaño de la ventana / Sets the window size
        self.inicio()               # Llama al método inicio() para crear la interfaz
        # Calls the inicio() method to build the interface
    
    def inicio(self):               # Método para construir los widgets de la ventana
        # Method to build the window widgets
        self.lista1 = []            # Crea una lista vacía para guardar los datos
        # Creates an empty list to store data

        labeln = Label(self.ven, text='Cual es tu nombre').pack()
        # Crea una etiqueta con el texto y la muestra en la ventana
        # Creates a label asking for the user's name and displays it
        
        self.nom = Entry(self.ven)  # Campo de entrada para el nombre
        # Input field for the user's name
        self.nom.pack(pady=4)       # Muestra el campo con un poco de espacio vertical
        # Displays the entry field with some vertical padding
        
        label1 = Label(self.ven, text='Ingresa una calificacion').pack()
        # Etiqueta para la primera calificación / Label for the first grade
        self.c1 = Entry(self.ven)   # Campo de entrada 1 / Entry field 1
        self.c1.pack(pady=4)        # Muestra el campo con espacio / Adds padding
        
        label2 = Label(self.ven, text='Ingresa otra calificacion').pack(pady=4)
        # Etiqueta para la segunda calificación / Label for the second grade
        self.c2 = Entry(self.ven)   # Campo de entrada 2 / Entry field 2
        self.c2.pack(pady=4)        # Muestra el campo / Displays the field
        
        label3 = Label(self.ven, text='Ingresa otra calificacion').pack(pady=4)
        # Etiqueta para la tercera calificación / Label for the third grade
        self.c3 = Entry(self.ven)   # Campo de entrada 3 / Entry field 3
        self.c3.pack(pady=4)        # Muestra el campo / Displays the field
        
        boton = Button(self.ven, text='Ordenar', command=self.ordenar).pack(pady=4)
        # Crea un botón que llama a la función ordenar() cuando se presiona
        # Creates a button that calls ordenar() when pressed

        self.ven.mainloop()         # Inicia el bucle principal de la ventana
        # Starts the main event loop of the window
    
    def ordenar(self):              # Método para organizar las calificaciones
        # Method to organize the grades
        try:                        # Bloque try para capturar errores de conversión
            # Try block to handle conversion errors
            nom = self.nom.get()    # Obtiene el nombre del campo de entrada
            # Gets the name from the input field
            c1 = int(self.c1.get()) # Convierte la primera calificación a entero
            # Converts the first grade to integer
            c2 = int(self.c2.get()) # Convierte la segunda calificación a entero
            # Converts the second grade to integer
            c3 = int(self.c3.get()) # Convierte la tercera calificación a entero
            # Converts the third grade to integer

            if (c1 > c2):           # Si la primera es mayor que la segunda
                # If the first grade is greater than the second
                if (c1 > c3):       # Si la primera también es mayor que la tercera
                    # If the first grade is also greater than the third
                    print(f'es mayor {c1}')  
                    # Muestra cuál es la calificación mayor / Shows the highest grade
                    self.lista1.append(nom)  # Agrega el nombre a la lista
                    # Adds the name to the list
                    self.lista1.append(c1)   # Agrega la calificación mayor
                    # Adds the highest grade
                    if (c2 > c3):            # Si la segunda es mayor que la tercera
                        # If the second grade is greater than the third
                        print(f'El del medio es {c2}')  
                        # Prints the middle grade
                        print(f'El menor es {c3}')      
                        # Prints the lowest grade
                        self.lista1.append(c2)          
                        self.lista1.append(c3)          
                        lista2.append(self.lista1)      
                        print(lista2)
                    else:                     # Si la tercera es mayor que la segunda
                        # If the third grade is greater than the second
                        print(f'El del medio es {c3}')  
                        print(f'El menor es {c2}')      
                        self.lista1.append(c3)
                        self.lista1.append(c2)
                        lista2.append(self.lista1)
                        print(lista2)
                else:                          # Si la tercera es mayor que la primera
                    # If the third grade is greater than the first
                    print(f'El mayor es {c3}')  
                    print(f'El medio es {c1}')  
                    print(f'El menor es {c2}')  
                    self.lista1.append(nom)
                    self.lista1.append(c3)
                    self.lista1.append(c1)
                    self.lista1.append(c2)
                    lista2.append(self.lista1)
                    print(lista2)
            else:                              # Si la segunda es mayor que la primera
                # If the second grade is greater than the first
                if (c2 > c3):                  # Si la segunda es mayor que la tercera
                    # If the second grade is greater than the third
                    print(f'El mayor es {c2}')  
                    self.lista1.append(nom)
                    self.lista1.append(c2)
                    if (c1 > c3):              # Si la primera es mayor que la tercera
                        # If the first grade is greater than the third
                        print(f'El del medio es {c1}')  
                        print(f'El menor es {c3}')      
                        self.lista1.append(c1)
                        self.lista1.append(c3)
                        lista2.append(self.lista1)
                        print(lista2)
                    else:                      # Si la tercera es mayor que la primera
                        # If the third grade is greater than the first
                        print(f'El del medio es {c3}')  
                        print(f'El menor es {c1}')      
                        self.lista1.append(c3)
                        self.lista1.append(c1)
                        lista2.append(self.lista1)
                        print(lista2)
                else:                          # Si la tercera es la mayor
                    # If the third grade is the highest
                    print(f'El mayor es {c3}')  
                    print(f'El medio es {c2}')  
                    print(f'El menor es {c1}')  
                    self.lista1.append(nom)
                    self.lista1.append(c3)
                    self.lista1.append(c2)
                    self.lista1.append(c1)
                    lista2.append(self.lista1)
                    print(lista2)
        except ValueError:                     # Si hay error de tipo al convertir a entero
            # If a conversion error occurs (non-numeric input)
            messagebox.showerror('Error', 'Introduce valores')
            # Muestra un mensaje de error en pantalla / Shows an error pop-up


lista2 = []                                  # Lista global para guardar todas las entradas
# Global list to store all user inputs

if __name__ == "__main__":                   # Verifica si se ejecuta directamente este archivo
    # Checks if this file is being run directly
    app = Ventana()                          # Crea una instancia de la clase Ventana
    # Creates an instance of the Ventana class
