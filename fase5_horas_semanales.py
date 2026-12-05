# Fase 5 - Evaluación Final POA
# Problema 5: Horas semanales por recurso
# Curso: Fundamentos de Programación (213022)

# Constante: límite de horas semanales
LIMITE_HORAS = 40

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_trabajadas = [
    ["Ana",    8, 9, 8, 10, 9],   # 44 horas
    ["Carlos", 8, 8, 8, 8, 8],    # 40 horas
    ["Laura",  7, 6, 8, 7, 6],    # 34 horas
    ["Pedro",  10, 9, 9, 8, 7],   # 43 horas
]


def analizar_jornada(fila):
    """Suma las horas de la semana y clasifica la jornada."""
    total = 0
    # Recorre los 5 días (posiciones 1 a 5 de la fila)
    for dia in range(1, 6):
        total = total + fila[dia]

    # Clasificación según el límite
    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Muestra el nombre, el total y la clasificación de cada recurso."""
    print("=" * 50)
    print("     INFORME DE HORAS SEMANALES POR RECURSO")
    print("=" * 50)
    print(f"{'Nombre':<10}{'Total horas':<15}{'Clasificación'}")
    print("-" * 50)

    # Recorre cada fila (cada persona) de la matriz
    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = analizar_jornada(fila)
        print(f"{nombre:<10}{total:<15}{clasificacion}")

    print("=" * 50)


# Programa principal
mostrar_informe(horas_trabajadas)
