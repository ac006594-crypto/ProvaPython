# Exercício 80: Solicita um número e exibe sua raiz quadrada, exibindo "Valor inválido" se ocorrer qualquer exceção.
import math

try:
    numero = float(input("Digite um número para calcular a raiz quadrada: "))
    raiz = math.sqrt(numero)
    print(f"A raiz quadrada de {numero} é: {raiz:.4f}")
except Exception:
    print("Valor inválido")
