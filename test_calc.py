from calc import soma,multiplicacao, subtracao

def test_soma():
    assert soma(2, 3) ==5

def test_soma_negativo():
    assert soma(-1,1) ==0

def test_multiplicacao():
    assert multiplicacao(2, 3) == 6

def test_subtracao():
    assert subtracao(5, 3) == 2