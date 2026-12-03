# Exercício 62: Multiplica dois números inteiros positivos utilizando apenas soma e o laço while.
n1 = int(input("Digite o primeiro número inteiro positivo: "))
n2 = int(input("Digite o segundo número inteiro positivo: "))

resultado = 0
contador = 0
while contador < n1:
    resultado += n2
    contador += 1

print(f"O resultado de {n1} x {n2} é: {resultado}")
