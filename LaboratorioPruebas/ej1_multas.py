"""Ejercicio 1: cálculo de multas de la biblioteca."""

DIAS_PRESTAMO = 14      # días que se puede tener un libro sin multa
MULTA_POR_DIA = 500     # pesos por cada día de atraso


def calcular_multa(dias_prestado):
    if dias_prestado <= DIAS_PRESTAMO:
        return 0
    return (dias_prestado - DIAS_PRESTAMO) * MULTA_POR_DIA
