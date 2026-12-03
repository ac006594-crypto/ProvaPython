# Exercício 98: Lê duas matrizes 4x3, calcula a soma em uma terceira matriz e exibe em formato de tabela.
matriz_a = []
matriz_b = []

print("--- Matriz A (4x3) ---")
for i in range(4):
    linha = []
    for j in range(3):
        linha.append(float(input(f"A[{i}][{j}]: ")))
    matriz_a.append(linha)

print("--- Matriz B (4x3) ---")
for i in range(4):
    linha = []
    for j in range(3):
        linha.append(float(input(f"B[{i}][{j}]: ")))
    matriz_b.append(linha)

matriz_soma = []
for i in range(4):
    linha = []
    for j in range(3):
        linha.append(matriz_a[i][j] + matriz_b[i][j])
    matriz_soma.append(linha)

print("\nMatriz Resultante (Soma):")
for linha in matriz_soma:
    for valor in linha:
        print(f"{valor:8.2f}", end=" ")
    print()
