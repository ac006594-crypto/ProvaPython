# Exercício 59a: Soma todos os números inteiros existentes entre 1 e 10000 utilizando o laço for.
soma = 0
for num in range(1, 10001):
    soma += num

print(f"A soma dos números de 1 a 10000 é: {soma}")
