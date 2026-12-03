# Programa principal (Etapa 4 - Commit 4): Solicita as 3 notas e usa a função externa de calculo_notas.py.
from calculo_notas import calcular_media_ponderada

n1 = float(input("Digite a nota da 1ª avaliação (peso 2): "))
n2 = float(input("Digite a nota da 2ª avaliação (peso 3): "))
n3 = float(input("Digite a nota da 3ª avaliação (peso 5): "))

media = calcular_media_ponderada(n1, n2, n3)
print(f"A média ponderada das avaliações é: {media:.2f}")
