from Funciones_Generales import *
from Funciones_Personajes import *
from Menu import menu

def main():
    """Función principal del programa que maneja el menú y las opciones del usuario.
    """
    matriz_personajes = []
    while True:
        
        opcion = menu()
        
        if opcion == 1:
            matriz_personajes = crear_matriz_de_personajes()
            print("Matriz de personajes creada exitosamente.")
        elif len(matriz_personajes) == 0:
            print("Error: Primero debe crear la matriz de personajes.")
            input("Presione Enter para continuar...")
        
        elif opcion == 2:
            if 'matriz_personajes' in locals():
                agregar_personaje(matriz_personajes)
            else:
                print("Error: Primero debe crear la matriz de personajes.")
                
        elif opcion == 3:
            print("Opción 3 seleccionada.")
            contar_personajes(matriz_personajes)

        elif opcion == 4:
            mostrar_y_contar_humanos(matriz_personajes)

        elif opcion == 5:
            mostrar_y_contar_no_humanos(matriz_personajes)

        elif opcion == 6:
            mostrar_quince_caracteres(matriz_personajes)

        elif opcion == 7:
            mostrar_info_saiyan(matriz_personajes)

        elif opcion == 8:
            mostrar_personajes_con_mas_poder(matriz_personajes)

        elif opcion == 9:
            mostrar_personajes_con_mas_inteligencia(matriz_personajes)

        elif opcion == 10:
            filtrar_promedios_velocidad(matriz_personajes)
            
        elif opcion == 11:
            pass

        elif opcion == 12:
            filtrar_mas_veloces_genero_no_binario(matriz_personajes)

        elif opcion == 13:
            pass

        elif opcion == 14:
            pass

        elif opcion == 15:
            pass

        elif opcion == 16:
            pass

        elif opcion == 22:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")
        input("Presione Enter para continuar...")    
        limpiar_pantalla()
        

main()