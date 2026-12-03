# Exercício 81: Lê dois números e calcula a divisão do primeiro pelo segundo, tratando erro de valor inválido e divisão por zero.
try:
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 / num2
    print(f"Resultado da divisão: {resultado:.4f}")
except ValueError:
    print("Erro: você digitou um valor inválido. Informe apenas números.")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")
