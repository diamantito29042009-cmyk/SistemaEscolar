GRADOS_VALIDOS = [
    "1er Grado",
    "2do Grado",
    "3er Grado",
    "4to Grado",
    "5to Grado",
    "6to Grado",
    "1er Año",
    "2do Año",
    "3er Año",
    "4to Año",
    "5to Año"
]

SECCIONES_VALIDAS = [
    "Sección Única",
    "A",
    "B",
    "C",
    "D",
    "E"
]

MATERIAS_VALIDAS = [
    "Matemáticas",
    "Castellano",
    "Idiomas",
    "Ambiente, ciencia y tecnología (Biología)",
    "Química",
    "Física",
    "G.H.S",
    "Orientación vocacional",
    "Tecnología"
]


def validar_nombre(nombre):
    """
    Verifica que el nombre no esté vacío.
    """

    return bool(nombre.strip())


def validar_apellido(apellido):
    """
    Verifica que el apellido no esté vacío.
    """

    return bool(apellido.strip())


def validar_nota(nota):
    """
    Verifica que la nota esté entre 0 y 20.
    """

    try:
        nota = float(nota)
        return 0 <= nota <= 20

    except ValueError:
        return False


def validar_grado(grado):
    """
    Verifica que el grado sea válido.
    """

    return grado in GRADOS_VALIDOS


def validar_seccion(seccion):
    """
    Verifica que la sección sea válida.
    """

    return seccion in SECCIONES_VALIDAS