def inicio(num):                                   # Define una función llamada inicio que recibe un parámetro num
    # Defines a function named 'inicio' that receives one parameter 'num'

    a = int(input('Escribe una calificacion\n'))   # Pide al usuario que ingrese una calificación y la convierte a entero
    # Asks the user to enter a grade and converts it to an integer

    num += 1                                       # Incrementa el contador de número de calificaciones
    # Increases the counter for the number of grades entered

    lista.append(a)                                # Agrega la calificación ingresada a la lista
    # Adds the entered grade to the list

    if num >= 5:                                   # Si ya se ingresaron 5 calificaciones o más
        # If 5 or more grades have been entered
        print(lista)                               # Muestra la lista completa de calificaciones
        # Prints the full list of grades
    else:                                          # Si todavía no se han ingresado 5 calificaciones
        # If fewer than 5 grades have been entered
        inicio(num)                                # Llama de nuevo a la función (recursión)
        # Calls the function again (recursion)


lista = []                                         # Crea una lista vacía para guardar las calificaciones
# Creates an empty list to store the grades

global num                                         # Declara la variable num como global
# Declares the variable 'num' as global

num = 0                                            # Inicializa el contador en 0
# Initializes the counter to 0

if __name__ == "__main__":                         # Comprueba si el script se ejecuta directamente
    # Checks if the script is being run directly
    inicio(num)                                    # Llama a la función inicio() para comenzar el proceso
    # Calls the inicio() function to start the process
