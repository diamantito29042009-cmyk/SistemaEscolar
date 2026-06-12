def calcular_promedio(estudiante):
    """
    Calcula el promedio de un estudiante.
    """

    if not estudiante.calificaciones:
        return 0

    suma_notas = sum(
        calificacion.nota
        for calificacion in estudiante.calificaciones
    )

    promedio = suma_notas / len(
        estudiante.calificaciones
    )

    return round(promedio, 2)


def esta_aprobado(estudiante):
    """
    Determina si el estudiante aprobó.
    Retorna:
    - True si aprobó
    - False si reprobó
    - None si no tiene notas
    """

    if not estudiante.calificaciones:
        return None

    return calcular_promedio(estudiante) >= 10


def obtener_mejor_nota(estudiante):
    """
    Retorna la nota más alta.
    """

    if not estudiante.calificaciones:
        return 0

    return max(
        calificacion.nota
        for calificacion in estudiante.calificaciones
    )


def obtener_peor_nota(estudiante):
    """
    Retorna la nota más baja.
    """

    if not estudiante.calificaciones:
        return 0

    return min(
        calificacion.nota
        for calificacion in estudiante.calificaciones
    )


def obtener_promedio_general(
    estudiantes
):

    estudiantes_con_notas = [
        estudiante
        for estudiante in estudiantes
        if estudiante.calificaciones
    ]

    if not estudiantes_con_notas:
        return 0

    suma = sum(
        calcular_promedio(estudiante)
        for estudiante in estudiantes_con_notas
    )

    promedio = (
        suma /
        len(estudiantes_con_notas)
    )

    return round(promedio, 2)


def obtener_mejor_estudiante(
    estudiantes
):

    estudiantes_con_notas = [
        estudiante
        for estudiante in estudiantes
        if estudiante.calificaciones
    ]

    if not estudiantes_con_notas:
        return None

    return max(
        estudiantes_con_notas,
        key=calcular_promedio
    )


def obtener_peor_estudiante(
    estudiantes
):

    estudiantes_con_notas = [
        estudiante
        for estudiante in estudiantes
        if estudiante.calificaciones
    ]

    if not estudiantes_con_notas:
        return None

    return min(
        estudiantes_con_notas,
        key=calcular_promedio
    )