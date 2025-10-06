import os
def limpiar_pantalla():
    """Limpia la pantalla
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def ingreso_entero(mensaje: str, mensaje_error: str,
                    minimo: int = None,
                    maximo: int = None) -> int:
    """
    Solicita al usuario que ingrese un número entero dentro de un rango específico.
    
    Args:
        mensaje (str): Mensaje que se muestra al usuario para solicitar el ingreso.
        mensaje_error (str): Mensaje que se muestra en caso de error.
        minimo (int, optional): Valor mínimo permitido. Si no se especifica, no hay límite inferior.
        maximo (int, optional): Valor máximo permitido. Si no se especifica, no hay límite superior.
    
    Returns:
        int: Número entero ingresado por el usuario que cumple con las condiciones.
    """
    numero = input(mensaje)
    numero = convertir_entero(numero)
    numero = validacion_entero(numero, mensaje_error, minimo, maximo)
    return numero

def ingreso_string(mensaje: str, mensaje_error: str,
                    largo_min: int = None,
                    largo_max: int = None) -> str:
    """Ingresa una cadena de texto y valida su longitud.

    Args:
        mensaje (str): Mensaje que se muestra al usuario para solicitar el ingreso.
        mensaje_error (str): Mensaje que se muestra en caso de error.
        largo_min (int, optional): minimo permitido. Defaults to None.
        largo_max (int, optional): maximo permitido. Defaults to None.

    Returns:
        str: Cadena de texto validada.
    """
    cadena = input(mensaje)
    cadena = validar_string(cadena, mensaje_error, largo_min, largo_max)
    return cadena
    
def validacion_entero(numero: int, mensaje_error: str,  minimo: int = None, maximo: int = None) -> int:
    """
    Valida si un número entero cumple con las condiciones especificadas.
    
    Args:
        numero (int): Número entero a validar.
        minimo (int, optional): Valor mínimo permitido. Si no se especifica, no hay límite inferior.
        maximo (int, optional): Valor.maxcdnimo permitido. Si no se especifica, no hay límite superior.
        mensaje_error (str): Mensaje que se muestra en caso de error.
    
    Returns:
        int: Número entero validado.
    """
    while numero == -1 or (minimo is not None and numero < minimo) or (maximo is not None and numero > maximo):
        print(mensaje_error)
        numero = convertir_entero(input("Reingrese: "))
    return numero

def validar_string(cadena: str, mensaje_error: str, largo_min: int = None, largo_max: int = None) -> str:
    """Valida si una cadena de texto cumple con las condiciones especificadas.

    Args:
        cadena (str): Cadena de texto a validar.
        mensaje_error (str): Mensaje que se muestra en caso de error.
        largo_min (int, optional): minimo permitido. Defaults to None.
        largo_max (int, optional): maximo permitido. Defaults to None.

    Returns:
        str: Cadena de texto validada.
    """
    while (largo_min is not None and len(cadena) < largo_min) or (largo_max is not None and len(cadena) > largo_max):
        print(mensaje_error)
        cadena = input("Reingrese: ")
    return cadena

def convertir_entero(numero: str) -> int:
    """
    Verifica si una cadena de texto puede ser convertida a un número entero.
    
    Args:
        numero (str): Cadena de texto a verificar.
    
    Returns:
        int: devuelve el numero entero si es posible convertirlo, de lo contrario devuelve -1.
    """
    try:
        int(numero)
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        return -1
    
    return int(numero)

def calcular_promedios(matriz: list, indice:int) -> float:
    """Calcula el promedio de una columna específica en la matriz.

    Args:
        matriz (list): Matriz principal de personajes.
        indice (int): Índice de la columna de la cual se calculará el promedio.

    Returns:
        float: Promedio de la columna especificada.
    """
    total = 0
    for personaje in matriz:
        total += personaje[indice]
    promedio = total / len(matriz)
    return promedio
def filtrar_matrices_general(matriz: list, indice: int, valor) -> list:
    """
    Filtra los personajes de una matriz en base a un valor en una columna específica.
    """
    matriz_filtrada = []

    for personaje in matriz:
        dato = personaje[indice]
        if isinstance(dato, (int, float)):
            try:
                valor_convertido = float(valor)
            except ValueError:
                continue  #esto salta al siguiente personaje si el valor no puede ser convertido a float
        else:
            valor_convertido = str(valor).lower()
            dato = str(dato).lower()

        if dato == valor_convertido:
            matriz_filtrada.append(personaje)

    return matriz_filtrada
