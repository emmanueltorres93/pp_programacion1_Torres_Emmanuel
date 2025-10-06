from Funciones_Generales import *

def menu() -> int:
    """Menu de opciones del programa.

    Returns:
        int: Opción seleccionada por el usuario.
    """
    print("\nMenú de opciones:\n")
    print("1- Crear matriz")
    print("2- Agregar personaje")
    print("3- Existencias (mostrar cantidad de personajes)")
    print("4- Existencias personajes  Human")
    print("5- Existencias personajes no Human")
    print("6- Mostrar detalles(15 primeros caracteres) de un personaje")
    print("7- Mostrar detalles Saiyan")
    print("8- Mostrar personajes con mas poder")
    print("9- Mostrar personajes con mas inteligencia")
    print("10- Mostrar personajes con menos velocidad")
    print("22- Salir")
    return ingreso_entero("Seleccione una opción: ", "Error: Opción no válida.", 1, 22)