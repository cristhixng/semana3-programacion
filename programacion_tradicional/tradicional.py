# Función para registrar los datos de una mascota
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota:")
    especie = input("Ingrese la especie de la mascota (ej. perro, gato):")
    edad = input("Ingrese la edad de la mascota (en años):")
    return nombre, especie, edad
def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)