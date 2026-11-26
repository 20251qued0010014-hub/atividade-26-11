from dois import calcular_preco

def test_calcular_preco_sem_desconto():
    assert calcular_preco(100, 0) == 100.00

def test_calcular_preco_com_desconto():
    assert calcular_preco(100, 20) == 80.00

def test_calcular_preco_desconto_100():
    assert calcular_preco(100, 100) == 0.00

def test_calcular_preco_valor_zero():
    assert calcular_preco(0, 20) == 0.00