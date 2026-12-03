# Exercício 56: Exibe a tabuada de um número informado pelo usuário utilizando o laço while.
numero = int(input("Digite o número para ver a tabuada: "))

i = 1
while i <= 10:
    print(f"{numero} x {i} = {numero * i}")
    i += 1
