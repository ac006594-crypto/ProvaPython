#apresentaçao
print("Um programa para calcular a média da pontuação de 12 jogadoresem um campeonato e identificar a maior.")
print()

#dados
pontos = []

for i in range(12):
    ponto = float(input("Insira a pontuação do jogador: "))
    pontos.append(ponto)

media = sum(pontos) / len(pontos)
maior_pontuaçao = max(pontos)


#saidas
print()
print(f"A média das pontuações é igual a: {media:.2f}")
print()
print(f"A maior pontuação é: {maior_pontuaçao:.2f}")