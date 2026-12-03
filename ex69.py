# Exercício 69: Solicita 4 números decimais e calcula o inverso (1 / numero) de cada um utilizando uma função.
def calcular_inverso(numero):
    return 1 / numero

for i in range(4):
    num = float(input(f"Digite o {i+1}º número: "))
    if num != 0:
        print(f"O inverso de {num} é: {calcular_inverso(num):.4f}")
    else:
        print("Não existe inverso de zero.")
