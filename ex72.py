# Exercício 72: Calcula a raiz de índice n de um número x qualquer (questão 30) utilizando uma função.
def calcular_raiz(x, n):
    return x ** (1 / n)

x = float(input("Digite o valor de x: "))
n = float(input("Digite o índice da raiz (n): "))

resultado = calcular_raiz(x, n)
print(f"A raiz de índice {n} de {x} é: {resultado:.4f}")
