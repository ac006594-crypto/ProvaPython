# Exercício 47: Calcula o IMC (peso / altura²) e verifica se está dentro da faixa normal (18,5 a 25) segundo a OMS.
peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = peso / (altura ** 2)
print(f"Seu IMC é: {imc:.2f}")

if imc < 18.5:
    print("Abaixo do peso recomendado.")
elif imc <= 25:
    print("Dentro da faixa normal segundo a O.M.S.")
else:
    print("Acima do peso recomendado.")
