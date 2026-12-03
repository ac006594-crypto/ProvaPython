# Exercício 30: Calcula a raiz de índice n de um número x qualquer (x^(1/n)).
x = float(input("Digite o valor de x: "))
n = float(input("Digite o índice da raiz (n): "))

raiz = x ** (1 / n)
print(f"A raiz de índice {n} de {x} é: {raiz:.4f}")
