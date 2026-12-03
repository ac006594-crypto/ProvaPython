# Exercício 65: Solicita números inteiros até o usuário digitar 0 e exibe a quantidade de pares e ímpares informados.
pares = 0
impares = 0

while True:
    num = int(input("Digite um número inteiro (0 para sair): "))
    if num == 0:
        break
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impares}")
