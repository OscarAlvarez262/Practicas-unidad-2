def inicio():
    lista1=[]
    nom = input('Escribe un nombre')
    c1= int(input('Escribe hna calificacion'))
    c2= int(input('Escribe hna calificacion'))
    c3= int(input('Escribe hna calificacion'))
    if (c1 > c2):
        if (c1>c3):
            print(f'es mayor {c1}')
            lista1.append(nom)
            lista1.append(c1)
            if (c2>c3):
                print(f'es el de en medio {c2}')
                print(f'es el menor {c3}')
                lista1.append(c2)
                lista1.append(c3)
                lista2.append(lista1)
            else:
                print(f'es el de en medio {c3}')
                print(f'es el menor {c2}')
                lista1.append(c3)
                lista1.append(c2)
                lista2.append(lista1)
        else:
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
            print(f'es el mayor {c2}')
            lista1.append(nom)
            lista1.append(c2)
            if (c1>c3):
                print(f'es el de en medio {c1}')
                print(f'es el menor {c3}')
                lista1.append(c1)
                lista1.append(c3)
                lista2.append(lista1)
            else:
                print(f'es el de en medio {c3}')
                print(f'es el menor {c1}')
                lista1.append(c3)
                lista1.append(c1)
                lista2.append(lista1)
        else:          
            print(f'es el de en medio {c2}')
            print(f'es el mayor {c3}')
            print(f'es el menor {c1}')
            lista1.append(nom)
            lista1.append(c3)
            lista1.append(c2)
            lista1.append(c1)
            lista2.append(lista1)




lista2=[]
if __name__=="__main__":
    inicio()
    while (True):
        a = input('Deseas otra persona')
        if a=='N'or a=='n'or a=='NO'or a=='no':
            print(lista2)
            break