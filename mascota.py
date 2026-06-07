
# Clase Mascota
class Mascota:

    # Constructor con atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar información
    def mostrar_info(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Método para simular una acción
    def hacer_sonido(self):
        print(self.nombre, "dice: ¡Guau Guau!")


# Creación de objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Perro", 5)

# Uso de métodos
print("Información de la primera mascota")
mascota1.mostrar_info()
mascota1.hacer_sonido()

print("\nInformación de la segunda mascota")
mascota2.mostrar_info()
mascota2.hacer_sonido() 

