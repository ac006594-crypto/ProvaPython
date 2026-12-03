# Exercício 70: Solicita 2 números inteiros e calcula o "dobro - 1" de cada valor utilizando uma função.
def dobro_menos_um(numero):
    return (numero * 2) - 1

for i in range(2):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    print(f"Resultado (dobro - 1): {dobro_menos_um(num)}")
