# Etapa 4: Calcula a média geométrica de 3 valores utilizando função em arquivo separado (funcoes_media.py).
from funcoes_media import calcular_media_geometrica

v1 = float(input("Digite o 1º valor: "))
v2 = float(input("Digite o 2º valor: "))
v3 = float(input("Digite o 3º valor: "))

resultado = calcular_media_geometrica(v1, v2, v3)
print(f"A média geométrica é: {resultado:.2f}")
