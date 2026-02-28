def calcular_promedio_niveles(lista_niveles):
    if len(lista_niveles) == 0:
        return 0
    promedio_m3 = sum(lista_niveles) / len(lista_niveles)
    return promedio_m3
