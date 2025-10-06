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
            mostrar_personajes_poder_inferior_saiyan(matriz_personajes)

        elif opcion == 12:
            matriz_no_binario = filtrar_no_binarios(matriz_personajes)
            filtrar_mas_veloces_genero_no_binario(matriz_no_binario)

        elif opcion == 13:
            filtrar_promedio_inteligencia_y_poder_raza_androide(matriz_personajes)

        elif opcion == 14:
            matriz_kryptonian = filtrar_raza_kryptonian(matriz_personajes)
            matriz_no_kryptonian = filtrar_no_kryptonian(matriz_personajes)
            mostrar_info_no_kryptonian_mayor_igual_poder_kryptonian(
            matriz_no_kryptonian,
            matriz_kryptonian
            )
        elif opcion == 15:
            mostrar_stats_no_saiyan_bajo_indice_de_ataque(matriz_personajes)

        elif opcion == 16:
            ordenar_por_inteligencia_descendente(matriz_personajes)
        elif opcion == 17:
            ordenar_no_human_por_menos_inteligencia_ascendente(matriz_personajes)
        elif opcion == 18:
            ordenar_no_human_por_mas_poder_descendente(matriz_personajes)
        elif opcion == 19:
            ordenar_por_velocidad_ascendente(matriz_personajes)
        elif opcion == 20:
            pass
        elif opcion == 21:
            pass

        elif opcion == 22:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")
        input("Presione Enter para continuar...")    
        limpiar_pantalla()
        

main()