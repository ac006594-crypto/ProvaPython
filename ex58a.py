# Exercício 58a: Solicita 6 números inteiros e apresenta a soma dos valores utilizando o laço for.
soma = 0
for i in range(6):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    soma += num

print(f"A soma dos valores é: {soma}")
