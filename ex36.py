# Exercício 36: Solicita dois números inteiros e verifica se a diferença absoluta entre eles é 10 ou menos usando abs().
n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

if abs(n1 - n2) <= 10:
    print("Os valores muito próximos")
else:
    print("Ok")
