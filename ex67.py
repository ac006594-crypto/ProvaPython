# Exercício 67: Lê números inteiros positivos até que um número negativo seja digitado e identifica o maior número.
maior = None

while True:
    num = int(input("Digite um número inteiro positivo (negativo para sair): "))
    if num < 0:
        break
    if maior is None or num > maior:
        maior = num

if maior is not None:
    print(f"O maior número digitado foi: {maior}")
else:
    print("Nenhum número positivo foi informado.")
