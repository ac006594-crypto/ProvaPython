# Módulo auxiliar (Etapas 4 e 5): Contém as funções de cálculo de média geométrica e média harmônica.
def calcular_media_geometrica(v1: float, v2: float, v3: float) -> float:
    return (v1 * v2 * v3) ** (1 / 3)

def calcular_media_harmonica(v1: float, v2: float, v3: float) -> float:
    return 3 / ((1 / v1) + (1 / v2) + (1 / v3))
