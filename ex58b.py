# Exercício 58b: Solicita 6 números inteiros e apresenta a soma dos valores utilizando o laço while.
soma = 0
i = 0
while i < 6:
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    soma += num
    i += 1

print(f"A soma dos valores é: {soma}")
