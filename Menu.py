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
    print("11- Mostrar personajes cuyo poder no superen el poder de personajes de raza Saiyan")
    print("12- Mostrar personajes No-Binarios con mas velocidad")
    print("13- Mostrar promedio de inteligencia y poder de los personajes que sean de raza Android")
    print("14- Mostrar la info completa de los personajes(No Kryptonian) que superen o igualen el promedio de poder de personajes de raza Kryptonian")
    print("15- Mostrar detalle de los personajes(No Saiyan) cuyos stats estén por debajo del índice de ataque Saiyan")
    print("16- Mostrar por más Inteligente: Ordenar la matriz según inteligencia descendente")
    print("17- Mostrar por menos Inteligente, ordenar la matriz según inteligencia Aascendente, de personajes cuya raza no sea Human")
    print("18- Mostrar por más Poder ordenar la matriz según poder descendente, de los personajes cuya raza no sea Human")
    print("19- Mostrar por más Velocidad: Ordenar la matriz según velocidad ascendente")
    print("20- Mostrar Todos los personajes agrupados por raza cada personaje de cada raza, debe estar ordenado según poder DES en su raza, Las razas en la matriz deben aparecer de forma Alfabética")
    print("21- Trasponer la matriz y mostrar su información prolija con una función que acepte ese tipo de matriz, además debe estar ordenada por Raza ASC")
    print("22- Salir\n")
    return ingreso_entero("Seleccione una opción: ", "Error: Opción no válida.", 1, 22)