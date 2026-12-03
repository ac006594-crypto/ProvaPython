# Exercício 29: Calcula a área da superfície de um cone dado o raio (r) e a geratriz (s).
import math

r = float(input("Digite o raio da base do cone (r): "))
s = float(input("Digite a geratriz do cone (s): "))

area_superficie = (math.pi * r * s) + (math.pi * (r ** 2))
print(f"A área da superfície do cone é: {area_superficie:.2f}")
