# ==============================================================================
# Curso: Fundamentos de Programación (213022_177)
# Actividad: Fase 5 - Evaluación Final POA (Problema 5)
# Estudiante: Ruben Calixto Amaya Camargo
# ==============================================================================

def evaluar_recurso(registro_recurso):
    """
    Calcula la suma total de horas semanales de un recurso y clasifica su jornada.
    Parámetro:
        registro_recurso (list): Lista con formato [Nombre, Lun, Mar, Mie, Jue, Vie]
    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0
    # Se recorren los índices del 1 al 5 correspondientes a los días de la semana
    for i in range(1, len(registro_recurso)):
        total_horas += registro_recurso[i]
    
    # Lógica de negocio: umbral de 40 horas semanales
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return total_horas, clasificacion


def mostrar_reporte(matriz_equipo):
    """
    Recorre la matriz de recursos e imprime el informe final en consola.
    """
    print("=" * 62)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':<13} | {'CLASIFICACIÓN'}")
    print("=" * 62)
    
    for fila in matriz_equipo:
        nombre = fila[0]
        horas_semanales, estado_jornada = evaluar_recurso(fila)
        print(f"{nombre:<20} | {horas_semanales:<13} | {estado_jornada}")
        
    print("=" * 62)


def main():
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Mendoza", 8, 8, 8, 8, 8],     # Total: 40 -> Horario estándar
        ["Laura Gómez", 9, 8.5, 9, 8, 9],      # Total: 43.5 -> Sobretiempo
        ["Andrés Rojas", 7, 8, 7.5, 8, 7],     # Total: 37.5 -> Horario estándar
        ["Sofía Navarro", 10, 9, 8, 8, 7]      # Total: 42 -> Sobretiempo
    ]
    
    print("\nINFORME SEMANAL DE HORAS TRABAJADAS POR EQUIPO\n")
    mostrar_reporte(matriz_horas)


if __name__ == "__main__":
    main()