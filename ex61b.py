# Exercício 61b: Lê 15 números inteiros e conta positivos, negativos e zeros utilizando o laço while.
positivos = 0
negativos = 0
zeros = 0
i = 0

while i < 15:
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1
    else:
        zeros += 1
    i += 1

print(f"Positivos: {positivos}")
print(f"Negativos: {negativos}")
print(f"Zeros: {zeros}")
