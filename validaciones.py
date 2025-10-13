class Validacion():
    def __init__(self):
        # EN: Initialize sum and average attributes
        # ES: Inicializar los atributos de suma y promedio
        self.suma = 0
        self.promedio = 0.0
        pass

    def ValidarNumeros(self,valor):
        # EN: Check if the input value is a number (all digits)
        # ES: Verificar si el valor de entrada es un número (solo dígitos)
        if valor.isdigit():
            return True
        else:
            return False

    def Promedio(self,lista):
        # EN: Calculate the sum of all elements in the list
        # ES: Calcular la suma de todos los elementos de la lista
        for i in lista:
            self.suma += i
        # EN: Calculate the average
        # ES: Calcular el promedio
        self.promedio = self.suma / len(lista)
        return self.promedio
