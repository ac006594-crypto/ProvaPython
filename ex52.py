# Exercício 52: Calculadora que lê dois números e executa operações (+, -, *, /, ** e \/ para raiz).
num1 = float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /, **, \\/ para raiz): ").strip()
num2 = float(input("Digite o segundo número (ou índice da raiz): "))

if operacao == "+":
    print(f"Resultado: {num1 + num2}")
elif operacao == "-":
    print(f"Resultado: {num1 - num2}")
elif operacao == "*":
    print(f"Resultado: {num1 * num2}")
elif operacao == "/":
    if num2 != 0:
        print(f"Resultado: {num1 / num2}")
    else:
        print("Erro: divisão por zero.")
elif operacao == "**":
    print(f"Resultado: {num1 ** num2}")
elif operacao == "\\/":
    if num2 != 0:
        print(f"Resultado: {num1 ** (1 / num2)}")
    else:
        print("Erro: índice da raiz não pode ser zero.")
else:
    print("Operação inválida.")
