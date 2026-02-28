import random

def generar_niveles_agua_m3(CantidadNiveles):
    niveles_m3 = []
    for _ in range(CantidadNiveles):
        nivel = random.randint(1, 200) 
        niveles_m3.append(nivel)
    return niveles_m3


resultado = generar_niveles_agua_m3(200)
print(resultado)
