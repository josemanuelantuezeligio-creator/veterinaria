import re

class Validador:

    @staticmethod
    def solo_letras(texto):
        return texto.isalpha()

    @staticmethod
    def solo_numeros(texto):
        return texto.isdigit()

    @staticmethod
    def validar_correo(correo):
        patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return re.match(patron, correo)

    @staticmethod
    def validar_edad(edad):
        return edad.isdigit() and len(edad) <= 2