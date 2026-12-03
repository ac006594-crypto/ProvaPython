# Exercício 63: Solicita o valor de x e calcula a soma dos primeiros 30 termos da série S = x/1 + x/2 + ... + x/30.
x = float(input("Digite o valor de x: "))

s = 0
for i in range(1, 31):
    s += x / i

print(f"O resultado da série S é: {s:.4f}")
