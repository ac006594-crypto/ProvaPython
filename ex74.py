# Exercício 74: Lê um número inteiro e verifica se é par ou ímpar importando a função eh_par de funcoes_par.py.
from funcoes_par import eh_par

numero = int(input("Digite um número inteiro: "))

if eh_par(numero):
    print("O número é par")
else:
    print("O número é ímpar")
