# Exercício 49: Lê três valores e verifica se eles podem formar um triângulo pela condição de existência.
x = float(input("Digite o primeiro lado (x): "))
y = float(input("Digite o segundo lado (y): "))
z = float(input("Digite o terceiro lado (z): "))

if (x + y > z) and (x + z > y) and (y + z > x):
    print("Os valores informados podem formar um triângulo.")
else:
    print("Os valores informados NÃO podem formar um triângulo.")
