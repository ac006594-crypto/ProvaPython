# Exercício 79: Solicita um número qualquer e exibe o dobro, tratando entradas inválidas com try/except.
try:
    numero = float(input("Digite um número qualquer: "))
    print(f"O dobro do número é: {numero * 2}")
except ValueError:
    print("Valor inválido.")
