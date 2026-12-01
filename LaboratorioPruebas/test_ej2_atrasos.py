from ej2_atrasos import esta_atrasado


def test_con_pocos_dias_no_esta_atrasado():
    assert esta_atrasado(5) is False


def test_con_muchos_dias_esta_atrasado():
    assert esta_atrasado(20) is True


def test_el_dia_14_todavia_no_esta_atrasado():
    assert esta_atrasado(14) is False


def test_el_dia_15_ya_esta_atrasado():
    assert esta_atrasado(15) is True
