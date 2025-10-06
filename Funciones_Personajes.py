from Funciones_Generales import *
import os
from utn_fra.datasets import (
    lista_nombre_heroes_pp, lista_alias_pp,
    lista_razas_pp, lista_generos_pp,
    lista_poderes_pp, lista_inteligencias_pp,
    lista_velocidades_pp
 )

def crear_matriz_de_personajes() -> list:
    """Crea una matriz de personajes a partir de listas predefinidas.

    Returns:
        list: Matriz principal de personajes.
    """
    
    matriz_personajes = []
    cantidad_personajes = len(lista_nombre_heroes_pp)
    # Se toman los datos de cada lista y se agrupan en una 
    # sublista por personaje y se agrega a la matriz principal.
    for i in range(cantidad_personajes):
        personaje = [
            lista_nombre_heroes_pp[i],
            lista_alias_pp[i],
            lista_razas_pp[i],
            lista_generos_pp[i],
            lista_poderes_pp[i],
            lista_inteligencias_pp[i],
            lista_velocidades_pp[i]
        ]
        matriz_personajes.append(personaje)

    return matriz_personajes

def agregar_personaje(matriz: list) -> bool:
    """Agrega un nuevo personaje a la matriz de personajes.

    Args:
        matriz (list): Matriz principal de personajes.

    """
    print("Ingrese los datos del nuevo personaje:")
    
    
    nuevo_personaje = ingresar_informacion_personaje(matriz)
    
    tamanio_inicial = len(matriz)
    matriz.append(nuevo_personaje)
    if tamanio_inicial == len(matriz):
        print("Error: No se pudo agregar el personaje.")
        return False
    else:
        print("Personaje agregado exitosamente.")
        return True
    
def ingresar_informacion_personaje(matriz : list) -> list:
    """Solicita al usuario que ingrese información para un nuevo personaje.
    Args:
        matriz (list): Matriz principal de personajes.

    Returns:
        list: Lista con la información del nuevo personaje.
    """
    # Solicitar y validar cada dato del personaje
    limpiar_pantalla()
    print("Ingrese la información del nuevo personaje:")
    nombre_heroe = ingreso_string("Nombre del héroe: ","Error: El nombre no puede estar vacío ni exceder los 50 caracteres.", 1, 50)
    alias = ingreso_string("Alias: ","Error: El alias no puede estar vacío ni exceder los 30 caracteres.", 1, 30)
    raza = ingreso_de_informacion_especifica(matriz, 2, "Ingrese la raza: ", "Error: Raza no válida.")
    genero = ingreso_de_informacion_especifica(matriz, 3, "Ingrese el género: ", "Error: Género no válido.")
    poder = ingreso_entero("Ingrese el poder (1-100): ","Error: Debe ingresar un número entre 1 y 100.", 1, 100)
    inteligencia = ingreso_entero("Ingrese el inteligencia (1-100): ","Error: Debe ingresar un número entre 1 y 100.", 1, 100)
    velocidad = ingreso_entero("Ingrese el velocidad (1-100): ","Error: Debe ingresar un número entre 1 y 100.", 1, 100)
    
    return [nombre_heroe, alias, raza, genero, poder, inteligencia, velocidad]
    
def ingreso_de_informacion_especifica(matriz: list, indice: int, mensaje: str, mensaje_error: str) -> str:
    """Solicita al usuario que ingrese una raza y la valida.

    Args:
        matriz (list): Matriz principal de personajes.
        indice (int): Índice de la columna que contiene la información buscada.
        mensaje (str): Mensaje que se muestra al usuario para solicitar el ingreso.
        mensaje_error (str): Mensaje que se muestra en caso de error.

    Returns:
        str: Raza ingresada y validada.
    """
    limpiar_pantalla()
    lista = conseguir_cadena_unicas(matriz, indice)
    print("Opciones disponibles:")
    for elemento in lista:
        print(f"- {elemento}")
    cadena = validar_lista_lowercase(lista, mensaje, mensaje_error)
    
    return cadena
def validar_lista_lowercase(lista: list, mensaje: str, mensaje_error: str) -> str:
    """Valida si un dato está en una lista, ignorando mayúsculas y minúsculas.

    Args:
        lista (list): Lista de elementos válidos.
        dato (str): Dato a validar.
        mensaje_error (str): Mensaje que se muestra en caso de error.

    Returns:
        str: Dato validado que está en la lista.
    """
    cadena = input(mensaje)
    is_ok = True
    while is_ok:
        cadena = encotrar_string_lowercase(lista, cadena, mensaje_error)
        if cadena == "":
            print(mensaje_error)
            cadena = input("Reingrese: ")
        else:
            is_ok = False
    return cadena

def encotrar_string_lowercase(lista: list, cadena: str, mensaje_error: str) -> str:
    """Valida si una cadena está vacía y la convierte a minúsculas.

    Args:
        lista (list): Lista de elementos válidos.
        cadena (str): Cadena a validar.
        mensaje_error (str): Mensaje que se muestra en caso de error.

    Returns:
        str: Cadena validada que está en la lista o cadena vacía si no se encuentra.
    """
    for i in range(len(lista)):
        if lista[i].lower() == cadena.lower():
            return lista[i]
    return ""


def conseguir_cadena_unicas(matriz: list, columna: int) -> list:
    """Obtiene una lista de cadenas únicas de una columna específica en la matriz.

    Args:
        matriz (list): Matriz principal de personajes.
        columna (int): Índice de la columna de la cual se extraerán las cadenas.

    Returns:
        list: Lista de cadenas únicas.
    """
    cadenas_unicas = []
    for fila in matriz:
        valor = fila[columna]
        if valor not in cadenas_unicas:
            cadenas_unicas.append(valor)
    return cadenas_unicas

def mostrar_personajes(matriz: list) -> bool:
    """Muestra la matriz de personajes en un formato legible.

    Args:
        matriz (list): Matriz principal de personajes.
    Returns:
        bool: True si la matriz se mostró correctamente, False si estaba vacía.
    """
    if len(matriz) == 0:
        print("La matriz está vacía.")
        return False
    
    for personaje in matriz:
        mostrar_personaje(personaje)
    return True
        
def mostrar_personaje(personaje: list) -> None:
    """Muestra la información de un personaje en un formato legible.

    Args:
        personaje (list): Lista con la información del personaje.
    """
    print(f"Nombre del héroe: {personaje[0]}")
    print(f"Alias: {personaje[1]}")
    print(f"Raza: {personaje[2]}")
    print(f"Género: {personaje[3]}")
    print(f"Poder: {personaje[4]}")
    print(f"Inteligencia: {personaje[5]}")
    print(f"Velocidad: {personaje[6]}")
    print("-" * 40)
def contar_personajes(matriz_personajes: list) -> int:
    """
    Cuenta la cantidad de personajes cargados en la matriz.

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    Returns:
        int: Cantidad total de personajes.
    """
    if len(matriz_personajes) == 0:
        print(" No hay personajes cargados en la matriz.")
        return 0
    else:
        cantidad = len(matriz_personajes)
        print(f" La cantidad de personajes es: {cantidad}")
        return cantidad
def mostrar_y_contar_no_humanos(matriz_personajes: list) -> int:
    """
    Muestra y cuenta los personajes cuya raza no sea 'Human'
    ni contenga la palabra 'Human' dentro de su raza compuesta.

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    Returns:
        int: Cantidad de personajes no sean human, ni compuestos de human.
    """
    if len(matriz_personajes) == 0:
        print("No hay personajes cargados en la matriz.")
        return 0

    contador_no_humanos = 0
    print("\n Personajes NO humanos:")
    print("-----------------")

    for personaje in matriz_personajes:
        raza = personaje[2]  
        if "human" not in raza.lower():
            contador_no_humanos += 1
            print(f"Nombre: {personaje[0]} | Raza: {personaje[2]}")

    print("-----------------")
    print(f"Total de personajes NO humanos: {contador_no_humanos}")
    return contador_no_humanos
def mostrar_y_contar_humanos(matriz_personajes: list) -> int:
    """
    Muestra y cuenta los personajes cuya raza sea 'Human'
    o contenga la palabra 'Human' dentro de su raza compuesta.

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    Returns:
        int: Cantidad de personajes human o compuestos.
    """
    if len(matriz_personajes) == 0:
        print(" No hay personajes cargados en la matriz.")
        return 0

    contador_humanos = 0
    print("\n Personajes NO humanos:")
    print("-----------------")

    for personaje in matriz_personajes:
        raza = personaje[2] 
        if "human" in raza.lower():
            contador_humanos += 1
            print(f"Nombre: {personaje[0]} | Raza: {personaje[2]}")

    print("-----------------")
    print(f"Total de personajes humanos: {contador_humanos}")
    return contador_humanos

def mostrar_quince_caracteres(matriz_peronajes: list) -> None:
    """Muestra los primeros 15 caracteres de cada cadena en la matriz.

    Args:
        matriz (list): Matriz principal de personajes.
    """
    for fila in matriz_peronajes:
        mostrar_personaje_quince_caracteres(fila)
        

def mostrar_personaje_quince_caracteres(personaje: list) -> None:
    """Muestra los primeros 15 caracteres de cada atributo de un personaje.

    Args:
        personaje (list): Lista que representa un personaje.
    """
    data = ""
    for i in range(len(personaje)):
        data += str(personaje[i]) + ","
    print (data[:15] + "...")

def mostrar_info_saiyan(matriz_personajes:list )-> list:
    """Muestra la información de los Saiyans.

    Args:
        matriz (list): Matriz principal de personajes.
    """
    
    
    matriz_personajes_saiyan = filtrar_matrices_general(matriz_personajes, 2, "Saiyan")
    

    for personaje in matriz_personajes:
        if personaje[2] == "Saiyan":
            mostrar_personaje(personaje)

    return matriz_personajes_saiyan
            
def mostrar_personajes_con_mas_poder(matriz_personajes: list) -> None:
    """
    Muestra los personajes con mayor poder.
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    if len(matriz_personajes) == 0:
        print(" La matriz está vacía. Primero debe crear o cargar los personajes.")
        return 

    mas_poderosos = 0
    personajes_mas_poderosos = []

    for personaje in matriz_personajes:
        poder = personaje[4]

        if poder > mas_poderosos:
            mas_poderosos = poder
            personajes_mas_poderosos = [personaje]
        elif poder == mas_poderosos:
            personajes_mas_poderosos.append(personaje) 

    print(" Personajes más poderosos ")
    print("-----------------")
    for personaje in personajes_mas_poderosos:
        mostrar_personaje(personaje)
    print(f"Hay {len(personajes_mas_poderosos)} personajes con {mas_poderosos} puntos de poder.")
    
    
def mostrar_personajes_con_mas_inteligencia(matriz_personajes: list) -> None:
    """
    Muestra los personajes con mayor inteligencia.
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    if len(matriz_personajes) == 0:
        print(" La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None

    mas_inteligentes = 0
    personajes_mas_inteligentes = []

    for personaje in matriz_personajes:
        inteligencia = personaje[5]

        if inteligencia > mas_inteligentes:
            # De encontrar un personaje con mayor inteligencia,
            # se reinicia la lista y se actualiza el valor máximo.
            mas_inteligentes = inteligencia
            personajes_mas_inteligentes = [personaje]
        elif inteligencia == mas_inteligentes:
            personajes_mas_inteligentes.append(personaje) 

    print(" Personajes más inteligentes ")
    print("-----------------")
    for personaje in personajes_mas_inteligentes:
        mostrar_personaje(personaje)
    print(f"Hay {len(personajes_mas_inteligentes)} personajes con {mas_inteligentes} puntos de inteligencia.")

def filtrar_promedios_velocidad(matriz_personajes: list) -> None:
    """
    Calcula el promedio de velocidad de los personajes y muestra aquellos cuya velocidad sea menor al promedio.

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    returns:
        None
    """
    limpiar_pantalla()
    promedio_velocidad = calcular_promedios(matriz_personajes, 6)

    contador = 0
    for personaje in matriz_personajes:
        if personaje[6] < promedio_velocidad:
            mostrar_personaje(personaje)
            contador += 1

    print(f"Hay {contador} personajes con velocidad menor al promedio.")
    print(f"El promedio de velocidad de los personajes es: {promedio_velocidad:.2f}")
    
def mostrar_personajes_poder_inferior_saiyan(matriz_personajes: list) -> None:
    """
    Muestra los personajes cuyo poder no supera al poder del Saiyan de menos poder.
    """
    limpiar_pantalla()
    matriz_saiyan = filtrar_matrices_general(matriz_personajes, 2, "Saiyan")

    if len(matriz_saiyan) == 0:
        print("No hay personajes Saiyan en la matriz.")
        return

    poder_min_saiyan = min([personaje[4] for personaje in matriz_saiyan])

    print(f"Poder máximo entre los Saiyan: {poder_min_saiyan}")
    print("Personajes cuyo poder no supera al poder Saiyan:")
    print("------------------------------------------------")

    contador = 0
    for personaje in matriz_personajes:
        if personaje[4] <= poder_min_saiyan:
            mostrar_personaje(personaje)
            contador += 1

    print(f"Total: {contador} personajes con poder menor o igual al de los Saiyan.")
def filtrar_no_binarios(matriz_personajes: list) -> list:
    """
    Devuelve una nueva matriz con todos los personajes de género No-Binario.
    """
    limpiar_pantalla()

    matriz_no_binarios = filtrar_matrices_general(matriz_personajes, 3, "No-Binario")

    if len(matriz_no_binarios) == 0:
        print("No hay personajes No-Binarios en la matriz.")
    else:
        print("Personajes No-Binarios encontrados:")
        print("-----------------")
        for personaje in matriz_no_binarios:
            mostrar_personaje(personaje)
        print(f"Total: {len(matriz_no_binarios)} personajes No-Binarios.\n")
        
    return matriz_no_binarios
def filtrar_mas_veloces_genero_no_binario(matriz_no_binario: list) -> None:
    """
    Filtrar/buscar en la matriz todos los personajes de género No-Binario y mostrar aquellos cuya velocidad sea la mayor.

    Args:
        matriz_no_binario (list): Matriz principal de personajes no binarios.

    returns:
        None
    """
    limpiar_pantalla()
    if len(matriz_no_binario) == 0:
        print(" La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None

    mas_veloces = 0
    mas_veloces_no_binarios = []

    for personaje in matriz_no_binario:
        velocidad = personaje[6]

        if velocidad > mas_veloces:
            # De encontrar un personaje con mayor velocidad,
            # se reinicia la lista y se actualiza el valor máximo.
            mas_veloces = velocidad
            mas_veloces_no_binarios = [personaje]
        elif velocidad == mas_veloces:
            mas_veloces_no_binarios.append(personaje) 

    print(" Personajes No-Binarios más veloces ")
    print("-----------------")
    for personaje in mas_veloces_no_binarios:
        mostrar_personaje(personaje)
    print(f"Hay {len(mas_veloces_no_binarios)} personajes No-Binarios con {mas_veloces} puntos de velocidad.")

def filtrar_raza_androide(matriz_personajes: list) -> list:
    """
    Devuelve una nueva matriz con todos los personajes de raza Androide.
    """
    limpiar_pantalla()

    matriz_androide = filtrar_matrices_general(matriz_personajes, 2, "Androide")

    if len(matriz_androide) == 0:
        print("No hay personajes Androide en la matriz.")
    else:
        print("Personajes Androide encontrados:")
        print("-----------------")
        for personaje in matriz_androide:
            mostrar_personaje(personaje)
        print(f"Total: {len(matriz_androide)} personajes Androide.\n")
        
    return matriz_androide

def filtrar_promedio_inteligencia_y_poder_raza_androide(matriz_androide: list) -> None:
    """
    Filtrar/buscar en la matriz todos los personajes de raza Androide y mostrar el promedio de inteligencia y poder.

    Args:
        matriz_androide (list): Matriz principal de personajes Androide.

    returns:
        None
    """
    limpiar_pantalla()
    if len(matriz_androide) == 0:
        print(" La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None

    promedio_inteligencia = calcular_promedios(matriz_androide, 5)
    promedio_poder = calcular_promedios(matriz_androide, 4)
    print("")
    print(f"Promedio de inteligencia es: {promedio_inteligencia:.2f} y el promedio de poder es: {promedio_poder:.2f} de la raza Androide.")
    
def filtrar_raza_kryptonian(matriz_personajes: list) -> list:
    """
    Devuelve una nueva matriz con todos los personajes de raza Kryptonian.
    """
    limpiar_pantalla()

    matriz_kryptonian = filtrar_matrices_general(matriz_personajes, 2, "Kryptonian")

    for personaje in matriz_kryptonian:
        if personaje[2] == "Kryptonian":
            mostrar_personaje(personaje)

    return matriz_kryptonian
        
def filtrar_no_kryptonian(matriz_personajes: list) -> list:
    """
    Devuelve una nueva matriz con todos los personajes que no sean "Kryptonian".
    """
    limpiar_pantalla()

    matriz_no_kryptonian = []

    for personaje in matriz_personajes:
        if personaje[2] != "Kryptonian":
            matriz_no_kryptonian.append(personaje)
    
    return matriz_no_kryptonian
def mostrar_info_no_kryptonian_mayor_igual_poder_kryptonian(matriz_no_kryptonian: list, matriz_kryptonian: list) -> None:
    """
    Muestra la info de los personajes que no sean raza Kryptonian
    y tienen un poder mayor o igual al máximo poder de los personajes Kryptonian.

    Args:
        matriz_no_kryptonian (list): Matriz principal de personajes no Kryptonian.
        matriz_kryptonian (list): Matriz principal de personajes Kryptonian.

    returns:
        None
    """
    if len(matriz_no_kryptonian) == 0:
        print("No hay personajes no Kryptonian en la matriz.")
        return None
    if len(matriz_kryptonian) == 0:
        print("No hay personajes Kryptonian en la matriz.")
        return None
    poder_max_kryptonian = max([personaje[4] for personaje in matriz_kryptonian])
    
    matriz_filtrada = [personaje for personaje in matriz_no_kryptonian if personaje[4] >= poder_max_kryptonian]

    if len(matriz_filtrada) == 0:
        print("No hay personajes no Kryptonian con un poder mayor o igual al máximo de los Kryptonian.")
    else:
        print("Personajes no Kryptonian con un poder mayor o igual al máximo de los Kryptonian:")
        print("-----------------")
        for personaje in matriz_filtrada:
            mostrar_personaje(personaje)
        print(f"Total: {len(matriz_filtrada)} personajes.")

def filtrar_personajes_no_saiyan(matriz_personajes: list) -> list:
    """
    Devuelve una nueva matriz con todos los personajes que no sean "Saiyan".
    """
    limpiar_pantalla()

    matriz_no_saiyan = []

    for personaje in matriz_personajes:
        if personaje[2] != "Saiyan":
            matriz_no_saiyan.append(personaje)

    return matriz_no_saiyan

def calcular_promedios_total_saiyan(matriz_personajes: list) -> float:
    """
    Calcula el índice de ataque promedio de los personajes Saiyan.
    Índice de ataque = (poder + inteligencia + velocidad) / 3

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    returns:
        float: Indice de ataque promedio de todos los Saiyan.
    """
    matriz_saiyan = filtrar_matrices_general(matriz_personajes, 2, "Saiyan")
    
    if len(matriz_saiyan) == 0:
        return 0

    suma_indices = 0
    for personaje in matriz_saiyan:
        poder = personaje[4]
        inteligencia = personaje[5]
        velocidad = personaje[6]
        indice_ataque = (poder + inteligencia + velocidad) / 3
        suma_indices += indice_ataque
    
    return suma_indices / len(matriz_saiyan)

def mostrar_stats_no_saiyan_bajo_indice_de_ataque(matriz_personajes: list) -> None:
    """
    Muestra las estadísticas de los personajes no Saiyan con un índice de ataque por debajo del ataque Saiyan.

    Args:
        matriz_personajes (list): Matriz principal de personajes.

    """
    limpiar_pantalla()

    if len(matriz_personajes) == 0:
        print(" La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None

    indice_ataque_saiyan = calcular_promedios_total_saiyan(matriz_personajes)

    if indice_ataque_saiyan == 0:
        print("No hay personajes Saiyan en la matriz.")
        return None

    print(f"Indice de ataque promedio de los Saiyan: {indice_ataque_saiyan:.2f} \n")
    print("Personajes no Saiyan con un indice de ataque por debajo del ataque Saiyan:")
    print("-----------------")
    
    

    total_no_saiyan = 0
    for personaje in matriz_personajes:
        if personaje[2] != "Saiyan":
            poder = personaje[4]
            inteligencia = personaje[5]
            velocidad = personaje[6]
            indice_ataque = (poder + inteligencia + velocidad) / 3

            if indice_ataque < indice_ataque_saiyan:
                mostrar_personaje(personaje)
                print(f"Indice de ataque: {indice_ataque:.2f}")
                print("-----------------")
                total_no_saiyan += 1

    if total_no_saiyan == 0:
        print("No hay personajes no Saiyan con un indice de ataque por debajo del ataque Saiyan.")
    else:
        print(f"Total: {total_no_saiyan} personajes encontrados.")

def ordenar_por_inteligencia_descendente(matriz_personajes: list) -> None:
    """
    Ordena y muestra la matriz según inteligencia descendente (mayor a menor).
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    limpiar_pantalla()
    
    if len(matriz_personajes) == 0:
        print("La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None
    
    for i in range(len(matriz_personajes) - 1):
        for j in range(len(matriz_personajes) - 1 - i):
            if matriz_personajes[j][5] < matriz_personajes[j + 1][5]:
                matriz_personajes[j], matriz_personajes[j + 1] = matriz_personajes[j + 1], matriz_personajes[j]
    
    print("Personajes ordenados por inteligencia (descendente):")
    print("-----------------")
    mostrar_personajes(matriz_personajes)

def ordenar_no_human_por_menos_inteligencia_ascendente(matriz_personajes: list) -> None:
    """
    Filtra personajes que no sean Human y los ordena por inteligencia ascendente (menor a mayor).
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    limpiar_pantalla()
    
    if len(matriz_personajes) == 0:
        print("La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None
    
    # Filtrar personajes no Human
    matriz_no_human = []
    for personaje in matriz_personajes:
        if "human" not in personaje[2].lower():
            matriz_no_human.append(personaje)
    
    if len(matriz_no_human) == 0:
        print("No hay personajes no Human en la matriz.")
        return None
    
    # Ordenar usando bubble sort ascendente
    for i in range(len(matriz_no_human) - 1):
        for j in range(len(matriz_no_human) - 1 - i):
            if matriz_no_human[j][5] > matriz_no_human[j + 1][5]:
                matriz_no_human[j], matriz_no_human[j + 1] = matriz_no_human[j + 1], matriz_no_human[j]
    
    print("Personajes No-Human ordenados por inteligencia (ascendente):")
    print("-----------------")
    mostrar_personajes(matriz_no_human)

def ordenar_no_human_por_mas_poder_descendente(matriz_personajes: list) -> None:
    """
    Filtra personajes que no sean Human y los ordena por poder descendente (mayor a menor).
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    limpiar_pantalla()
    
    if len(matriz_personajes) == 0:
        print("La matriz está vacía. Primero debe crear o cargar los personajes.")
        return
    
    # Filtrar personajes no Human
    matriz_no_human = []
    for personaje in matriz_personajes:
        if "human" not in personaje[2].lower():
            matriz_no_human.append(personaje)
    
    if len(matriz_no_human) == 0:
        print("No hay personajes no Human en la matriz.")
        return None
    
    # Ordenar usando bubble sort descendente
    for i in range(len(matriz_no_human) - 1):
        for j in range(len(matriz_no_human) - 1 - i):
            if matriz_no_human[j][4] < matriz_no_human[j + 1][4]:
                matriz_no_human[j], matriz_no_human[j + 1] = matriz_no_human[j + 1], matriz_no_human[j]
    
    print("Personajes No-Human ordenados por poder (descendente):")
    print("-----------------")
    mostrar_personajes(matriz_no_human)

def ordenar_por_velocidad_ascendente(matriz_personajes: list) -> None:
    """
    Ordena y muestra la matriz según velocidad ascendente (menor a mayor).
    
    Args:
        matriz_personajes (list): Matriz principal de personajes.
    """
    limpiar_pantalla()
    
    if len(matriz_personajes) == 0:
        print("La matriz está vacía. Primero debe crear o cargar los personajes.")
        return None
    
    # Ordenar usando bubble sort ascendente
    for i in range(len(matriz_personajes) - 1):
        for j in range(len(matriz_personajes) - 1 - i):
            if matriz_personajes[j][6] > matriz_personajes[j + 1][6]:
                matriz_personajes[j], matriz_personajes[j + 1] = matriz_personajes[j + 1], matriz_personajes[j]
    
    print("Personajes ordenados por velocidad (ascendente):")
    print("-----------------")
    mostrar_personajes(matriz_personajes)