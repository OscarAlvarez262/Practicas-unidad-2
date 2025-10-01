
from validaciones import Validacion
Val = Validacion()

class Principal():
    def __init__(self):# metodo principal y apuntador
        self.lista=[]
        self.num=0
        self.a =""
        
    def inicio(self):
        self.a =input('Escribe una calificacion\n')
        if Val.ValidarNumeros(self.a):
            self.num += 1
            self.lista.append(int(self.a))
            if self.num >= 5:
                print(self.lista)
                print(f'El promedio es {Val.Promedio(self.lista)}')
            else:
                self.inicio()
        else:
            print('No es un numero')
            self.inicio()

if __name__=='__main__':
    app = Principal()
    app.inicio()