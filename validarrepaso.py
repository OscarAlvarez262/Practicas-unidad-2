class validar():
    def __init__(self):
        # EN: Initialize an index attribute for string validation
        # ES: Inicializar un atributo índice para la validación de cadenas
        self.index = 0
        pass
    
    def ValidarAscii(self,valor):
        # EN: Count digits and letters in the input string
        # ES: Contar números y letras en la cadena de entrada
        con = 0
        con2 = 0
        for i in valor:
            # EN: Check if character is a digit (ASCII 48-57)
            # ES: Verificar si el carácter es un número (ASCII 48-57)
            if ord(i) >= 48 and ord(i) <= 57:
                con += 1
            # EN: Check if character is a letter (uppercase or lowercase)
            # ES: Verificar si el carácter es una letra (mayúscula o minúscula)
            if (ord(i) >= 65 and ord(i) <= 90) or (ord(i) >= 97 and ord(i) <= 122):
                con2 += 1
        
        # EN: Determine the type of input based on counts
        # ES: Determinar el tipo de entrada según los conteos
        if con == len(valor):
            return "Numeros"
        elif con2 == len(valor):
            return "Letras"
        else:
            return "Letras y numeros"

    def ValidarConError(self,valor):
        # EN: Validate input using try-except for integers and floats
        # ES: Validar la entrada usando try-except para enteros y flotantes
        a = 0
        b = 0.0
        try:
            a = int(valor)
            return "Numeros"
        except ValueError:
            try:
                b = float(valor)
                return "Es numero real o con decimales"
            except ValueError:
                return "letras o numeros"

    def ValidarConString(self,valor):
        # EN: Recursively check if the string contains an '@' symbol
        # ES: Revisar recursivamente si la cadena contiene un símbolo '@'
        
        # EN: Base case: if index is within the string length
        # ES: Caso base: si el índice está dentro de la longitud de la cadena
        if self.index < len(valor):
            if valor[self.index] == '@':
                return "Si es un correo"
            else:
                if self.index < len(valor):
                    self.index += 1
                    # EN: Recursive call to continue searching
                    # ES: Llamada recursiva para continuar buscando
                    return self.ValidarConString(valor)
                else:
                    return "No es un correo"
        else:
            return "No es un correo"
