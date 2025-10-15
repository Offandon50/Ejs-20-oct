# Clase vacía
class Utilidades:
    """ Un staticmethod es aquel que se puede llamar directamente utilizando a la clase.
     No accede a ningún atriburo propio no a self, es solo un objeto de validacion y herramienta.
     Por ejemplo, podemos acceder a Utilidades.sum_digitos(1234) directamente"""
    @staticmethod
    def suma_digitos(n):
        suma = 0
        for i in str(n):
            suma += int(i)
        return suma 

    # Es primo    
    @staticmethod
    def es_primo(n):
        if n < 2:
            return False 
        for i in range(2,n-1):
            if n%i == 0:
                return False 
        return True 
    
    # Factorial
    @staticmethod
    def factorial(n):
        # No hay método factorial para números negativos
        if n<0:
            raise ValueError("Números negativos no admitidos")
        elif n == 0 or n == 1:
            return 1 
        result = 1
        for i in range(1,n+1):
            result = result * i
        return result
    
    #Palíndromo
    @staticmethod
    def es_palindromo(string):
        count = 0
        for i in string:
            compare = string[len(string) - count - 1]
            count += 1
            if i != compare:
                return False
        return True


# COMPROBACIONES
print(Utilidades.suma_digitos(23453))    
print(f"{Utilidades.es_primo(2)}, {Utilidades.es_primo(34)}")
print(Utilidades.factorial(3))
for i in ["Ala", "abccba", "Hola"]:
    print(f"Método A: {Utilidades.es_palindromo(i)}")
    
        
    

        
        
        
        

