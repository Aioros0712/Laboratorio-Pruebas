"""Ejercicio 3: decidir si un estudiante puede llevarse otro libro."""

MAX_PRESTAMOS = 3
MAX_PRESTAMOS_PROFESOR = 5


def puede_prestar(prestamos_activos, tiene_multa, es_profesor=False):
    if tiene_multa:
        return False
    limite = MAX_PRESTAMOS_PROFESOR if es_profesor else MAX_PRESTAMOS
    return prestamos_activos < limite
