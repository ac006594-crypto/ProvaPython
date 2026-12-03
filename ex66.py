# Exercício 66: Calcula o fatorial de um número inteiro usando laço de repetição e alerta caso seja negativo.
num = int(input("Digite um número inteiro para calcular o fatorial: "))

if num < 0:
    print("Números negativos não possuem fatorial.")
else:
    fatorial = 1
    for i in range(1, num + 1):
        fatorial *= i
    print(f"{num}! = {fatorial}")
