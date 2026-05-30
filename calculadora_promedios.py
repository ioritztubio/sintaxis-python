#!/usr/bin/env python3

def ingresar_calificaciones() -> tuple[list[str], list[float]]:
    """
    Solicita al usuario que ingrese materias y calificaciones.
    
    Retorna:
        tuple: (materias, calificaciones) - Listas con nombres y sus calificaciones.
        Retorna ([], []) si no se ingresa ninguna materia.
    """
    materias = []
    calificaciones = []
    print("A continuación podrá ingresar sus materias y calificaciones para futuras operaciones. \n")
    while True: 
        materia = input("Ingrese el nombre de la materia: ").strip()
        if not materia:
            print("El nombre de la materia no puede estar vacío.")
            continue
        
        materias.append(materia)
        while True:
            try:
                calificacion = float(input("Ingrese la calificación obtenida para dicha materia (0 - 10): \n"))
                if 0 <= calificacion <= 10:
                    calificaciones.append(calificacion)
                    break
                print("Valor de calificación no válida.")
            except ValueError:
                print("Introduzca un número")
        continuar = input("Desea seguir introduciendo asignaturas? [Y/n]: \n")
        if continuar.lower() == "n":
            break
    
    if not materias:
        print("No se ingresó ninguna calificación.")
        return [], []
        
    print(f"Calificaciones introducidas: {materias} {calificaciones}")
    return materias, calificaciones

def calcular_promedio(calificaciones: list[float]) -> float:
    """
    Calcula el promedio de una lista de calificaciones.
    
    Parámetros:
        calificaciones: Lista de valores numéricos.
    
    Retorna:
        float: Promedio redondeado a 2 decimales. Retorna 0.0 si la lista está vacía.
    """
    if not calificaciones:
        return 0.0
    return round(sum(calificaciones) / len(calificaciones), 2)
    
def determinar_estado(calificaciones: list[float], umbral: float = 5.0) -> tuple[list[int], list[int]]:
    """
    Clasifica las calificaciones en aprobadas y reprobadas según el umbral.
    
    Parámetros:
        calificaciones: Lista de calificaciones.
        umbral: Valor mínimo para aprobar (por defecto 5.0).
    
    Retorna:
        tuple: (aprobadas, reprobadas) - Listas con índices de cada categoría.
    """
    if not calificaciones:
        return [], []
    
    aprobadas = [i for i,cal in enumerate(calificaciones) if cal >= umbral]
    reprobadas = [j for j,cal in enumerate(calificaciones) if cal < umbral]
            
    return aprobadas, reprobadas

def encontrar_extremos(calificaciones: list[float]) -> tuple[int, int]:
    """
    Encuentra los índices de la calificación más alta y más baja.
    
    Parámetros:
        calificaciones: Lista de calificaciones.
    
    Retorna:
        tuple: (índice_mínimo, índice_máximo). Retorna (-1, -1) si la lista está vacía.
    """
    if not calificaciones:
        return -1, -1
    i_min = calificaciones.index(min(calificaciones))
    i_max = calificaciones.index(max(calificaciones))
    return i_min, i_max

def mostrar_resumen(materias: list[str], calificaciones: list[float], promedio: float, aprobadas: list[int], reprobadas: list[int], i_min: int, i_max: int) -> None:
    """
    Muestra un resumen completo de las calificaciones del usuario.
    
    Parámetros:
        materias: Lista de nombres de materias.
        calificaciones: Lista de calificaciones.
        promedio: Promedio general.
        aprobadas: Índices de materias aprobadas.
        reprobadas: Índices de materias reprobadas.
        i_min: Índice de la calificación mínima.
        i_max: Índice de la calificación máxima.
    """
    print("\nRESUMEN DE CALIFICACIONES\n")
    print("\nTodas las materias con sus calificaciones:")
    for materia, calificacion in zip(materias, calificaciones):
        print(f"  - {materia}: {calificacion}")
    
    print(f"\nPromedio general: {promedio}")
    print(f"Materias aprobadas: {[materias[i] for i in aprobadas]}")
    print(f"Materias reprobadas: {[materias[j] for j in reprobadas]}")
    print(f"Materia con mejor calificación: {materias[i_max]} ({calificaciones[i_max]})")
    print(f"Materia con peor calificación: {materias[i_min]} ({calificaciones[i_min]})")
    print("="*50)


def main():
    """
    Función principal que ejecuta el programa de cálculo de promedios.
    """
    materias, calificaciones = ingresar_calificaciones()
    
    if not calificaciones:
        print("No hay calificaciones que procesar.")
        return
    
    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones)
    i_min, i_max = encontrar_extremos(calificaciones)

    mostrar_resumen(materias, calificaciones, promedio, aprobadas, reprobadas, i_min, i_max)
    
    print("\n¡Gracias por usar la calculadora de promedios. ¡Hasta luego!")
if __name__ == "__main__":
    main()