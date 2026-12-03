# Etapa 5: Substitui a média geométrica pela média harmônica de 3 valores usando funcoes_media.py.
from funcoes_media import calcular_media_harmonica

try:
    v1 = float(input("Digite o 1º valor: "))
    v2 = float(input("Digite o 2º valor: "))
    v3 = float(input("Digite o 3º valor: "))

    resultado = calcular_media_harmonica(v1, v2, v3)
    print(f"A média harmônica é: {resultado:.2f}")
except ValueError:
    print("Erro: valor inválido informado. Digite apenas números.")
except ZeroDivisionError:
    print("Erro: não é possível calcular a média harmônica com valor igual a zero.")
