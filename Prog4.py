from tkinter import *                           # Importa todos los componentes del módulo tkinter
# Imports all components from the tkinter module

from tkinter import messagebox                   # Importa messagebox para mostrar mensajes emergentes
# Imports messagebox to display pop-up messages (info/error)


class ventana():                                 # Define una clase llamada 'ventana'
    # Defines a class called 'ventana'
    
    def __init__(self):                          # Método constructor: se ejecuta al crear el objeto
        # Constructor method: runs automatically when the object is created
        self.ven = Tk()                          # Crea el objeto principal de la ventana
        # Creates the main window object
        self.ven.title('Programa 1 con ventanas')# Establece el título de la ventana
        # Sets the window title
        self.ven.geometry('400x200')             # Define el tamaño de la ventana (ancho x alto)
        # Sets the window size (width x height)
        self.inicio()                            # Llama al método inicio() para crear los widgets
        # Calls the inicio() method to create the widgets
    
    def inicio(self):                            # Método que construye la interfaz gráfica
        # Method that builds the graphical interface
        Label(self.ven, text='Usuario').pack(pady=10)  
        # Crea una etiqueta con el texto 'Usuario' y la agrega a la ventana
        # Creates a label with text 'Usuario' and adds it to the window
        
        self.us = Entry(self.ven)                # Crea un campo de texto para el nombre de usuario
        # Creates a text entry field for the username
        self.us.pack(pady=3)                     # Muestra el campo con espacio vertical
        # Displays the entry field with vertical padding
        
        Label(self.ven, text='Password').pack(pady=10)  
        # Crea una etiqueta con el texto 'Password' y la agrega a la ventana
        # Creates a label with text 'Password' and adds it to the window
        
        self.pas = Entry(self.ven)               # Crea un campo de texto para la contraseña
        # Creates a text entry field for the password
        self.pas.pack(pady=3)                    # Muestra el campo de contraseña
        # Displays the password entry field
        
        boton = Button(self.ven, text='Aceptar', command=self.revisar).pack(pady=5)
        # Crea un botón con texto 'Aceptar' que ejecuta el método revisar() al hacer clic
        # Creates a button labeled 'Aceptar' that calls the revisar() method when clicked
        
        self.ven.mainloop()                      # Inicia el bucle principal de la interfaz gráfica
        # Starts the main event loop of the graphical interface
    
    def revisar(self):                           # Método que valida el usuario y la contraseña
        # Method that validates the username and password
        try:                                     # Bloque try para capturar posibles errores
            # Try block to catch possible input errors
            U = str(self.us.get())               # Obtiene el texto del campo de usuario
            # Gets the text from the username entry field
            P = str(self.pas.get())              # Obtiene el texto del campo de contraseña
            # Gets the text from the password entry field
            
            if U == 'admin' and P == '12345':    # Comprueba si usuario y contraseña son correctos
                # Checks if username and password are correct
                messagebox.showinfo('Validacion', 'Usuario y contraseña correctos')
                # Muestra un mensaje de validación exitosa
                # Displays a success message
            else:                                # Si las credenciales son incorrectas
                # If credentials are incorrect
                messagebox.showerror('Error', 'Credenciales incorrectas')
                # Muestra un mensaje de error
                # Displays an error message
        except ValueError:                       # Si ocurre un error inesperado de tipo
            # If an unexpected type error occurs
            messagebox.showerror('Error', 'Introduce datos')
            # Muestra un mensaje de error general
            # Displays a general error message


if __name__ == '__main__':                       # Verifica si el script se ejecuta directamente
    # Checks if the script is being run directly
    app = ventana()                              # Crea una instancia de la clase ventana
    # Creates an instance of the 'ventana' class
