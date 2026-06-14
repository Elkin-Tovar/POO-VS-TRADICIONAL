class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso

     #Método para mostrar la información
    def registrar_informacion(self):
        print("\n----- INFORMACIÓN DE LA MASCOTA -----")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        print(f"Peso: {self.peso} kg")

     # Método para hacer un sonido
    def hacer_sonido(self):
        print(f"{self.nombre} está haciendo un sonido.")
        