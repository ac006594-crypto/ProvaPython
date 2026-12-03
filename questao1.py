#apresentaçao
print("Um programa para determinar o quanto uma pessoa deve pagar ao cinema de acordo com seu consumo")
print()

#dados
pacotes_pipoca = int(input("Insira a quantidade de pipocas que você deseja: "))
qtde_refrigerante = int(input("Insira a quantidade de refri que você deseja: "))

#processamento
valor = pacotes_pipoca * 22.50 + qtde_refrigerante * 12.25

#saida
print(f"O valor a ser cobrado é de {valor:.2f} reais.")