# Exercício 37: Solicita a temperatura em graus Celsius e informa se está elevada (27°C ou mais) ou ok.
temperatura = float(input("Digite a temperatura em graus Celsius: "))

if temperatura >= 27:
    print("Temperatura elevada")
else:
    print("Temperatura ok")
