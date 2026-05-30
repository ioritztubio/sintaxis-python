#!/usr/bin/env python3

def ingresar_calificaciones() -> tuple[list[str], list[float]]:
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
    if not calificaciones:
        return 0.0
    return round(sum(calificaciones) / len(calificaciones), 2)
    
def determinar_estado(calificaciones: list[float], umbral: float = 5.0) -> tuple[list[int], list[int]]:
    if not calificaciones:
        return [], []
    
    aprobadas = [i for i,cal in enumerate(calificaciones) if cal >= umbral]
    reprobadas = [j for j,cal in enumerate(calificaciones) if cal < umbral]
            
    return aprobadas, reprobadas

def encontrar_extremos(calificaciones: list[float]) -> tuple[int, int]:
    if not calificaciones:
        return -1, -1
    i_min = calificaciones.index(min(calificaciones))
    i_max = calificaciones.index(max(calificaciones))
    return i_min, i_max

def main():
    materias, calificaciones = ingresar_calificaciones()
    
    if not calificaciones:
        print("No hay calificaciones que procesar.")
        return
    
    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones)
    i_min, i_max = encontrar_extremos(calificaciones)

    print(f"\nEl promedio general de sus calificaciones es: {promedio}")
    print(f"Materias aprobadas: {[materias[i] for i in aprobadas]}")
    print(f"Materias reprobadas: {[materias[j] for j in reprobadas]}")
    print(f"Materia con mejor calificación: {materias[i_max]} con calificación {calificaciones[i_max]}")
    print(f"Materia con peor calificación: {materias[i_min]} con calificación {calificaciones[i_min]}")
    
if __name__ == "__main__":
    main()