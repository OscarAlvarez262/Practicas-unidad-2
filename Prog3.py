from tkinter import *                       # Importa todas las clases y funciones del módulo tkinter
# Imports all classes and functions from the tkinter module

from tkinter import messagebox               # Importa el módulo messagebox para mostrar cuadros de diálogo
# Imports messagebox to show pop-up dialogs (information or error)

def ventana():                               # Define una función llamada ventana (crea la interfaz)
    # Defines a function named 'ventana' (creates the interface)
    
    def revisar():                           # Función interna que revisa usuario y contraseña
        # Inner function that checks the username and password
        try:                                 # Intenta ejecutar el siguiente bloque
            # Try to execute the following block
            U = str(us.get())                # Obtiene el texto ingresado en el campo de usuario
            # Gets the text entered in the username entry field
            P = str(pas.get())               # Obtiene el texto ingresado en el campo de contraseña
            # Gets the text entered in the password entry field
            
            if U == 'admin' and P == '12345':# Si el usuario y la contraseña son correctos
                # If the username and password are correct
                messagebox.showinfo('Validacion', 'Usuario y contraseña correctos')
                # Muestra un cuadro de información confirmando el acceso
                # Displays an info dialog confirming access granted
            else:                            # Si no coinciden
                # If credentials are incorrect
                messagebox.showerror('Error', 'Credenciales incorrectas')
                # Muestra un cuadro de error informando credenciales incorrectas
                # Displays an error dialog for incorrect credentials
        except ValueError:                   # Si ocurre un error de tipo (no esperado)
            # If a type conversion or input error occurs
            messagebox.showerror('Error', 'Introduce datos')
            # Muestra un mensaje de error general
            # Displays a general error message
    
    ven = Tk()                               # Crea la ventana principal (objeto Tk)
    # Creates the main window (Tk object)
    ven.title('Programa 1 con ventanas')     # Establece el título de la ventana
    # Sets the window title
    ven.geometry('400x200')                  # Define el tamaño de la ventana (ancho x alto)
    # Sets the window size (width x height)

    Label(ven, text='Usuario').pack(pady=10) # Crea una etiqueta con el texto “Usuario” y la coloca
    # Creates a label with the text "Usuario" and places it on the window
    
    us = Entry(ven)                          # Crea un campo de texto para ingresar el usuario
    # Creates an entry field to input the username
    us.pack(pady=3)                          # Coloca el campo de texto en la ventana con espaciado
    # Places the entry field with vertical padding
    
    Label(ven, text='Password').pack(pady=10)# Crea una etiqueta con el texto “Password” y la coloca
    # Creates a label with the text "Password" and places it on the window
    
    pas = Entry(ven)                         # Crea un campo de texto para la contraseña
    # Creates an entry field for the password
    pas.pack(pady=3)                         # Coloca el campo de contraseña con espacio vertical
    # Places the password field with vertical spacing
    
    boton = Button(ven, text='Aceptar', command=revisar).pack(pady=5)
    # Crea un botón con el texto “Aceptar” y asigna la función revisar al comando
    # Creates a button labeled "Aceptar" and assigns the 'revisar' function to it

    # La función revisar() se ejecuta cuando el usuario presiona el botón
    # The revisar() function is executed when the user clicks the button
    
    ven.mainloop()                           # Inicia el bucle principal de la interfaz gráfica
    # Starts the main loop of the GUI (keeps the window open until closed)



if __name__ == '__main__':                   # Verifica si el archivo se ejecuta directamente
    # Checks if the script is being run directly
    ventana()                                # Llama a la función ventana() para iniciar el programa
    # Calls the ventana() function to start the program
