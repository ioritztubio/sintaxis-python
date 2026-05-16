def ingresar_calificaciones() -> tuple[list[str], list[float]]:
        materias = []
        calificaciones = []
        while True: 
            print("A continuación podrá ingresar sus materias y calificaciones para futuras operaciones. \n")
            materia = input("Ingrese el nombre de la materia: ")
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
        print(f"Calificaciones introducidas: {materias} {calificaciones}")
        return materias, calificaciones

def calcular_promedio(calificaciones: list[float]) -> float:
    return sum(calificaciones) / len(calificaciones)
    
def determinar_estado(calificaciones: list[float], umbral: float = 5.0) -> tuple[list[int], list[int]]:
    aprobadas = [i for i,cal in enumerate(calificaciones) if cal >= umbral]
    reprobadas = [j for j,cal in enumerate(calificaciones) if cal < umbral]
            
    return aprobadas, reprobadas

def encontrar_extremos(calificaciones : list[float]) -> tuple[int, int]:
    i_min = calificaciones.index(min(calificaciones))
    i_max = calificaciones.index(max(calificaciones))
    return i_min, i_max