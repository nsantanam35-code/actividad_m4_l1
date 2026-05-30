# 1. Exploración teórica
# ¿Qué es la programación orientada a objetos?
# Es un paradigma que organiza el código en "objetos" que combinan datos y comportamientos.
# ¿En qué se diferencia de la programación estructurada?
# La estructurada usa funciones y secuencias; la POO modela entidades del mundo real.
# Ejemplo cotidiano: Un automóvil (atributos: color, motor; métodos: acelerar, frenar).

# 2. Definición de una clase simple
class Perro:
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self.edad = edad
        self.raza = raza

    def ladrar(self):
        print("¡Guau!")

mi_perro = Perro("Firulais", 3, "Labrador")
mi_perro.ladrar()

# 3. Diferenciar conceptos
# Clase: El plano o molde. Objeto: La entidad creada. Instancia: El acto de crear el objeto.
# Atributo: Variable dentro de la clase. Estado: Valores actuales de esos atributos.
# Método: Función dentro de la clase. Comportamiento: La acción que realiza el objeto.

# 4. Principios de POO
class PerroEncapsulado:
    def __init__(self, nombre, edad, raza):
        self._nombre = nombre
        self._edad = edad
        self._raza = raza

    def mostrar_info(self):
        return f"Nombre: {self._nombre}, Edad: {self._edad}, Raza: {self._raza}"

# Abstracción: Es ocultar detalles complejos y mostrar solo lo necesario.
# En este ejemplo, representamos al perro solo con atributos esenciales para el programa.
