# Exercício 59b: Soma todos os números inteiros existentes entre 1 e 10000 utilizando o laço while.
soma = 0
num = 1
while num <= 10000:
    soma += num
    num += 1

print(f"A soma dos números de 1 a 10000 é: {soma}")
