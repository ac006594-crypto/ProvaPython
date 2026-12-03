# Etapa 3: Substitui a média aritmética de 4 valores pela média geométrica de 3 valores.
v1 = float(input("Digite o 1º valor: "))
v2 = float(input("Digite o 2º valor: "))
v3 = float(input("Digite o 3º valor: "))

media_geometrica = (v1 * v2 * v3) ** (1 / 3)
print(f"A média geométrica é: {media_geometrica:.2f}")
