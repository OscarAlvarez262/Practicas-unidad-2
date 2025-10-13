from tkinter import *
from tkinter import messagebox

class inicio():
    def __init__(self):
        # EN: Create main window object
        # ES: Crear el objeto de la ventana principal
        self.ven = Tk()
        # EN: Set the window title
        # ES: Establecer el título de la ventana
        self.ven.title('Tarea con ventanas')
        # EN: Set the window size (width x height)
        # ES: Establecer el tamaño de la ventana (ancho x alto)
        self.ven.geometry('300x300')
        # EN: Call the method to create the window widgets
        # ES: Llamar al método para crear los widgets de la ventana
        self.ventana()   

        
    def ventana(self):
        # EN: Add a label and entry for student name
        # ES: Agregar una etiqueta y entrada para el nombre del alumno
        Label(self.ven,text='Nombre alumno').pack(pady=10)
        self.nom = Entry(self.ven)
        self.nom.pack(pady=3)
        
        # EN: Add a label and entry for grade 1
        # ES: Agregar una etiqueta y entrada para la calificación 1
        Label(self.ven,text='Calificacion 1').pack(pady=10)
        self.c1 = Entry(self.ven)
        self.c1.pack(pady=3)
        
        # EN: Add a label and entry for grade 2
        # ES: Agregar una etiqueta y entrada para la calificación 2
        Label(self.ven,text='Calificacion 2').pack(pady=10)
        self.c2 = Entry(self.ven)
        self.c2.pack(pady=3)
        
        # EN: Add a label and entry for grade 3
        # ES: Agregar una etiqueta y entrada para la calificación 3
        Label(self.ven,text='Calificacion 3').pack(pady=10)
        self.c3 = Entry(self.ven)
        self.c3.pack(pady=3)
        
        # EN: Add a button to save data and call the revisar method
        # ES: Agregar un botón para guardar los datos y llamar al método revisar
        boton = Button(self.ven,text='Guardar',command=self.revisar).pack(pady=5)
        
        # EN: Start the Tkinter event loop
        # ES: Iniciar el bucle de eventos de Tkinter
        self.ven.mainloop()
        
    def revisar(self):
        # EN: Create a temporary list to store name and grades
        # ES: Crear una lista temporal para almacenar nombre y calificaciones
        lista1=[]
        # EN: Get data from entry widgets
        # ES: Obtener los datos de los widgets de entrada
        nom = str(self.nom.get())
        c1= int(self.c1.get())
        c2= int(self.c2.get())
        c3= int(self.c3.get())
        
        # EN: Compare grades to determine highest, middle, and lowest
        # ES: Comparar calificaciones para determinar mayor, medio y menor
        if (c1 > c2):
            if (c1>c3):
                messagebox.showinfo('informacion',f'el mayor es{c1}')
                lista1.append(nom)
                lista1.append(c1)
                if (c2>c3):
                    messagebox.showinfo('Informacion',f'el de en medio es {c2}')
                    messagebox.showinfo('Informacion',f'es el menor {c3}')
                    lista1.append(c2)
                    lista1.append(c3)
                    lista.append(lista1)
                else:
                    messagebox.showinfo('Informacion',f'el de en medio es{c3}')
                    messagebox.showinfo('Informacion',f'es el menor {c2}')
                    lista1.append(c3)
                    lista1.append(c2)
                    lista.append(lista1)
            else:
                messagebox.showinfo('Informacion',f'el de en medio es{c1}')
                messagebox.showinfo('informacion',f'el mayor es{c3}')
                messagebox.showinfo('Informacion',f'es el menor {c2}')
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c1)
                lista1.append(c2)
                lista.append(lista1)
        else:
            if (c2>c3):
                messagebox.showinfo('informacion',f'el mayor es{c2}')
                lista1.append(nom)
                lista1.append(c2)
                if (c1>c3):
                    messagebox.showinfo('Informacion',f'el de en medio es{c1}')
                    messagebox.showinfo('Informacion',f'es el menor {c3}')
                    lista1.append(c1)
                    lista1.append(c3)
                    lista.append(lista1)
                else:
                    messagebox.showinfo('Informacion',f'el de en medio es{c3}')
                    messagebox.showinfo('Informacion',f'es el menor {c1}')
                    lista1.append(c3)
                    lista1.append(c1)
                    lista.append(lista1)
            else:          
                messagebox.showinfo('Informacion',f'el de en medio es{c2}')
                messagebox.showinfo('informacion',f'el mayor es{c3}')
                messagebox.showinfo('Informacion',f'es el menor {c1}')
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c2)
                lista1.append(c1)
                lista.append(lista1)
        
        # EN: Ask if the user wants to add another student
        # ES: Preguntar si el usuario desea agregar otro alumno
        resp=messagebox.askyesno('Informacion','deseas agregar otro alumno')
        if resp:
            # EN: If yes, do nothing (the window stays open)
            # ES: Si es sí, no hacer nada (la ventana permanece abierta)
            pass
        else:
            # EN: Show the final list and exit
            # ES: Mostrar la lista final y salir
            messagebox.showinfo('Informacion',lista)
            exit

# EN: Global list to store all students and their grades
# ES: Lista global para almacenar todos los alumnos y sus calificaciones
lista=[]
if __name__=="__main__":
    # EN: Start the GUI application
    # ES: Iniciar la aplicación de la GUI
    app=inicio()
