import json

from models.estudiante import Estudiante


ARCHIVO_ESTUDIANTES = "data/estudiantes.json"


def cargar_estudiantes():
    try:
        with open(
            ARCHIVO_ESTUDIANTES,
            "r",
            encoding="utf-8"
        ) as archivo:

            datos = json.load(archivo)

            return [
                Estudiante.from_dict(estudiante)
                for estudiante in datos
            ]

    except FileNotFoundError:
        return []


def guardar_estudiantes(estudiantes):
    datos = [
        estudiante.to_dict()
        for estudiante in estudiantes
    ]

    with open(
        ARCHIVO_ESTUDIANTES,
        "w",
        encoding="utf-8"
    ) as archivo:

        json.dump(
            datos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


def agregar_estudiante(estudiante):
    estudiantes = cargar_estudiantes()

    estudiantes.append(estudiante)

    guardar_estudiantes(estudiantes)


def buscar_estudiante(nombre_completo):
    estudiantes = cargar_estudiantes()

    for estudiante in estudiantes:

        if (
            estudiante.nombre_completo.lower()
            ==
            nombre_completo.lower()
        ):
            return estudiante

    return None


def generar_nuevo_id():
    estudiantes = cargar_estudiantes()

    if not estudiantes:
        return 1

    return max(
        estudiante.id
        for estudiante in estudiantes
    ) + 1


def buscar_estudiante_por_id(id_estudiante):
    estudiantes = cargar_estudiantes()

    for estudiante in estudiantes:

        if estudiante.id == id_estudiante:
            return estudiante

    return None


def eliminar_estudiante(id_estudiante):
    estudiantes = cargar_estudiantes()

    estudiantes_filtrados = [
        estudiante
        for estudiante in estudiantes
        if estudiante.id != id_estudiante
    ]

    guardar_estudiantes(estudiantes_filtrados)


def actualizar_estudiante(estudiante_actualizado):

    estudiantes = cargar_estudiantes()

    for indice, estudiante in enumerate(estudiantes):

        if estudiante.id == estudiante_actualizado.id:

            estudiantes[indice] = (
                estudiante_actualizado
            )

            break

    guardar_estudiantes(estudiantes)