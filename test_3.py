from tres import verificar_idade

def test_verificar_idade():
    assert verificar_idade(17) == False
    assert verificar_idade(18) == True
    assert verificar_idade(19) == True
    