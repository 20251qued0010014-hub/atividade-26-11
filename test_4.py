from quatro import calcular_media

def test_calcular_media():
    assert calcular_media([0, 0, 0]) == "Nota fora do intervalo [0, 10]"
    assert calcular_media([-1, -2, -3]) == "Nota fora do intervalo [0, 10]"
    assert calcular_media([6, 6, 6]) == 6
    assert calcular_media([5, 5, 5]) == 5
    assert calcular_media([7, 7, 7]) == 7
    