from validaciones import Validacion            # Importa la clase Validacion desde el archivo validaciones.py
# Imports the 'Validacion' class from the 'validaciones.py' file

Val = Validacion()                             # Crea un objeto de la clase Validacion para usar sus métodos
# Creates an instance of the Validacion class to use its methods


class Principal():                             # Define una clase llamada Principal
    # Defines a class called Principal
    
    def __init__(self):                        # Método constructor: se ejecuta al crear un objeto de la clase
        # Constructor method: runs when an object of the class is created
        self.lista = []                        # Lista para almacenar las calificaciones ingresadas
        # List to store the entered grades
        self.num = 0                           # Contador para llevar el número de calificaciones
        # Counter to track how many grades have been entered
        self.a = ""                            # Variable temporal para guardar la entrada del usuario
        # Temporary variable to store the user input
        
    def inicio(self):                          # Método principal del programa
        # Main method of the program
        self.a = input('Escribe una calificacion\n')  
        # Solicita al usuario que ingrese una calificación
        # Asks the user to enter a grade
        
        if Val.ValidarNumeros(self.a):         # Verifica si la entrada es un número válido usando la clase Validacion
            # Checks if the input is a valid number using the Validacion class
            self.num += 1                      # Incrementa el contador de calificaciones
            # Increments the grade counter
            self.lista.append(int(self.a))     # Convierte la calificación a entero y la agrega a la lista
            # Converts the grade to integer and appends it to the list
            
            if self.num >= 5:                  # Si ya se ingresaron 5 calificaciones
                # If 5 grades have been entered
                print(self.lista)              # Muestra la lista de calificaciones
                # Prints the list of grades
                print(f'El promedio es {Val.Promedio(self.lista)}')  
                # Calcula y muestra el promedio usando el método Promedio()
                # Calculates and prints the average using the Promedio() method
            else:                              # Si aún no se ingresan las 5 calificaciones
                # If fewer than 5 grades have been entered
                self.inicio()                  # Llama de nuevo al método (recursividad)
                # Calls the method again (recursion)
        else:                                  # Si la entrada no es un número
            # If the input is not a valid number
            print('No es un numero')           # Muestra un mensaje de error
            # Displays an error message
            self.inicio()                      # Vuelve a pedir la entrada al usuario
            # Calls the method again to ask for new input


if __name__ == '__main__':                     # Comprueba si el archivo se está ejecutando directamente
    # Checks if the file is being run directly
    app = Principal()                          # Crea una instancia de la clase Principal
    # Creates an instance of the Principal class
    app.inicio()                               # Llama al método inicio() para iniciar el programa
    # Calls the inicio() method to start the program
