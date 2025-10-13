def inicio():
    # EN: Create a temporary list to store the name and grades
    # ES: Crear una lista temporal para almacenar el nombre y las calificaciones
    lista1=[]
    
    # EN: Ask the user for a name
    # ES: Pedir al usuario un nombre
    nom = input('Escribe un nombre')
    
    # EN: Ask the user for three grades (converted to integers)
    # ES: Pedir al usuario tres calificaciones (convertidas a enteros)
    c1= int(input('Escribe hna calificacion'))
    c2= int(input('Escribe hna calificacion'))
    c3= int(input('Escribe hna calificacion'))
    
    # EN: Compare grades to determine the order: highest, middle, lowest
    # ES: Comparar calificaciones para determinar el orden: mayor, medio, menor
    if (c1 > c2):
        if (c1>c3):
            # EN: c1 is the highest
            # ES: c1 es la mayor
            print(f'es mayor {c1}')
            lista1.append(nom)
            lista1.append(c1)
            if (c2>c3):
                # EN: c2 is middle, c3 is lowest
                # ES: c2 es la del medio, c3 es la menor
                print(f'es el de en medio {c2}')
                print(f'es el menor {c3}')
                lista1.append(c2)
                lista1.append(c3)
                lista2.append(lista1)
            else:
                # EN: c3 is middle, c2 is lowest
                # ES: c3 es la del medio, c2 es la menor
                print(f'es el de en medio {c3}')
                print(f'es el menor {c2}')
                lista1.append(c3)
                lista1.append(c2)
                lista2.append(lista1)
        else:
            # EN: c3 is highest, c1 is middle, c2 is lowest
            # ES: c3 es la mayor, c1 es la del medio, c2 es la menor
            print(f'es el de en medio {c1}')
            print(f'es el mayor {c3}')
            print(f'es el menor {c2}')
            lista1.append(nom)
            lista1.append(c3)
            lista1.append(c1)
            lista1.append(c2)
            lista2.append(lista1)
    else:
        if (c2>c3):
            # EN: c2 is highest
            # ES: c2 es la mayor
            print(f'es el mayor {c2}')
            lista1.append(nom)
            lista1.append(c2)
            if (c1>c3):
                # EN: c1 is middle, c3 is lowest
                # ES: c1 es la del medio, c3 es la menor
                print(f'es el de en medio {c1}')
                print(f'es el menor {c3}')
                lista1.append(c1)
                lista1.append(c3)
                lista2.append(lista1)
            else:
                # EN: c3 is middle, c1 is lowest
                # ES: c3 es la del medio, c1 es la menor
                print(f'es el de en medio {c3}')
                print(f'es el menor {c1}')
                lista1.append(c3)
                lista1.append(c1)
                lista2.append(lista1)
        else:          
            # EN: c3 is highest, c2 is middle, c1 is lowest
            # ES: c3 es la mayor, c2 es la del medio, c1 es la menor
            print(f'es el de en medio {c2}')
            print(f'es el mayor {c3}')
            print(f'es el menor {c1}')
            lista1.append(nom)
            lista1.append(c3)
            lista1.append(c2)
            lista1.append(c1)
            lista2.append(lista1)


# EN: Global list to store all persons and their ordered grades
# ES: Lista global para almacenar todas las personas y sus calificaciones ordenadas
lista2=[]

if __name__=="__main__":
    # EN: Start the program and ask for additional persons
    # ES: Iniciar el programa y preguntar por más personas
    inicio()
    while (True):
        # EN: Ask if the user wants to enter another person
        # ES: Preguntar si el usuario desea ingresar otra persona
        a = input('Deseas otra persona')
        if a=='N'or a=='n'or a=='NO'or a=='no':
            # EN: Print the final list and exit loop
            # ES: Imprimir la lista final y salir del bucle
            print(lista2)
            break
