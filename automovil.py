
# PROGRAMA: CLASE AUTOMOVIL

# Definimos la clase
class Automovil:

    # Constructor con tres atributos
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    # Primer método
    def encender(self):
        print(f"El automóvil {self.marca} está encendido.")

    # Segundo método
    def mostrar_informacion(self):
        print("----- INFORMACIÓN DEL AUTOMÓVIL -----")
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)


# Creamos dos objetos diferentes
automovil1 = Automovil("Toyota", "Corolla", "Rojo")
automovil2 = Automovil("Chevrolet", "Spark", "Azul")

# Mostramos la información de los objetos
automovil1.mostrar_informacion()
automovil1.encender()

print()

automovil2.mostrar_informacion()
automovil2.encender()
