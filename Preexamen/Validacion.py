
class validacionexamen():
    def __init__(self):
        # EN: Counter used for recursion control / ES: Contador usado para el control de la recursividad
        self.con = 0

    #Validate lowercase letters / Validar letras minúsculas
    def validarMi(self, num):
        # EN: Base case – if index reaches the end of string, it’s valid / ES: Caso base – si el índice llega al final, es válido
        if self.con >= len(num):
            self.con = 0
            return True
        # EN: Check if the current character is lowercase (ASCII 97–122) / ES: Verifica si el carácter actual es minúscula (ASCII 97–122)
        if ord(num[self.con])>=97 and ord(num[self.con])<=122:
            self.con +=1
            return self.validarMi(num)  # EN: Recursive call / ES: Llamada recursiva
        else:
            self.con = 0
            return False  # EN: Return false if invalid character / ES: Retorna falso si hay un carácter inválido

    #Validate uppercase letters / Validar letras mayúsculas
    def validarMa(self, num):
        if self.con >= len(num):
            self.con = 0
            return True
        # EN: Check if current character is uppercase (ASCII 65–90) / ES: Verifica si el carácter actual es mayúscula (ASCII 65–90)
        if ord(num[self.con])>=65 and ord(num[self.con])<=90:
            self.con +=1
            return self.validarMa(num)
        else:
            self.con = 0
            return False

    #Validate numbers / Validar números
    def validarnu(self, num):
        if self.con >= len(num):
            self.con = 0
            return True
        # EN: Check if current character is a number (ASCII 48–57) / ES: Verifica si el carácter actual es un número (ASCII 48–57)
        if ord(num[self.con])>=47 and ord(num[self.con])<=58:
            self.con +=1
            return self.validarnu(num)
        else:
            self.con = 0
            return False

