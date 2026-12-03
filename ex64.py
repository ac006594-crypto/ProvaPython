# Exercício 64: Solicita números inteiros continuamente até o usuário digitar 0 e exibe a soma dos valores informados.
soma = 0

while True:
    num = int(input("Digite um número inteiro (0 para sair): "))
    if num == 0:
        break
    soma += num

print(f"A soma dos valores informados é: {soma}")
