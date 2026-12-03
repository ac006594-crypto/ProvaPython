# Exercício 75: Lê dois números inteiros e verifica a paridade de ambos reaproveitando funcoes_par.py.
from funcoes_par import eh_par

n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

p1 = eh_par(n1)
p2 = eh_par(n2)

if p1 and p2:
    print("Ambos são pares")
elif not p1 and not p2:
    print("Ambos são ímpares")
else:
    print("Um é par e o outro é ímpar")
