from ej3_prestamos import puede_prestar


def test_sin_prestamos_ni_multa_puede_prestar():
    assert puede_prestar(0, tiene_multa=False) is True


def test_con_dos_prestamos_todavia_puede():
    assert puede_prestar(2, tiene_multa=False) is True


def test_con_tres_prestamos_ya_no_puede():
    assert puede_prestar(3, tiene_multa=False) is False


def test_con_multa_no_puede_aunque_no_tenga_libros():
    assert puede_prestar(0, tiene_multa=True) is False


def test_profesor_con_cuatro_prestamos_puede():
    assert puede_prestar(4, tiene_multa=False, es_profesor=True) is True


def test_profesor_con_cinco_prestamos_ya_no_puede():
    assert puede_prestar(5, tiene_multa=False, es_profesor=True) is False


def test_profesor_con_multa_no_puede():
    assert puede_prestar(0, tiene_multa=True, es_profesor=True) is False
