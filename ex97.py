# Exercício 97: Lê uma matriz 2x2 e calcula o seu determinante (det = a*d - b*c).
matriz = []
for i in range(2):
    linha = []
    for j in range(2):
        val = float(input(f"Digite o elemento [{i}][{j}]: "))
        linha.append(val)
    matriz.append(linha)

det = (matriz[0][0] * matriz[1][1]) - (matriz[0][1] * matriz[1][0])
print(f"Determinante da matriz 2x2: {det}")
