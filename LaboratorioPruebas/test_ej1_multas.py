from ej1_multas import calcular_multa


def test_sin_atraso_no_hay_multa():
    assert calcular_multa(10) == 0


def test_un_dia_de_atraso_cuesta_500():
    assert calcular_multa(15) == 500


def test_exactamente_14_dias_no_hay_multa():
    assert calcular_multa(14) == 0


def test_veinte_dias_cuesta_3000():
    assert calcular_multa(20) == 3000


def test_cero_dias_no_hay_multa():
    assert calcular_multa(0) == 0
