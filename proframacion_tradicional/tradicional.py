# Función para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    peso = input("Ingrese el peso de la mascota (kg): ")

    return nombre, especie, edad, peso


# Función para mostrar la información de la mascota
def mostrar_mascota(nombre, especie, edad, peso):
    print("\n----- INFORMACIÓN DE LA MASCOTA -----")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")
    print(f"Peso    : {peso} kg")


# Programa principal
datos = registrar_mascota()

nombre = datos[0]
especie = datos[1]
edad = datos[2]
peso = datos[3]

mostrar_mascota(nombre, especie, edad, peso)