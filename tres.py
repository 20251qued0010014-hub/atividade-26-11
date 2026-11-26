#• Crie uma função que informe se a idade é maior ou igual a
#18.
#• Teste as idades 17, 18 e 19.
#• Teste também idade zero e idade negativa.
#• Decida como a função deve tratar entradas inválidas.
#– Exemplo, True e False.

def verificar_idade(idade): 
    if idade < 0:
        return "Idade inválida"
    elif idade >= 18:
        return True
    else:
        return False