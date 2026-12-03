# Módulo auxiliar (Questão 78): Contém as funções para cálculo da área da superfície de figuras geométricas.
import math

def area_esfera(r: float) -> float:
    return 4 * math.pi * (r ** 2)

def area_cone(r: float, h: float) -> float:
    return math.pi * r * (r + math.sqrt((r ** 2) + (h ** 2)))

def area_cubo(a: float) -> float:
    return 6 * (a ** 2)

def area_prisma_regular(l: float, w: float, h: float) -> float:
    return 2 * ((l * w) + (l * h) + (w * h))

def area_cilindro(r: float, h: float) -> float:
    return 2 * math.pi * r * (r + h)

def area_piramide_quadrada(a: float, h: float) -> float:
    return (a ** 2) + 2 * a * math.sqrt(((a / 2) ** 2) + (h ** 2))
