def calcular_media(notas):
    for nota in notas:
        if nota <= 0 or nota > 10:
            return "Nota fora do intervalo [0, 10]"
    
    media = sum(notas) / len(notas)
    return media