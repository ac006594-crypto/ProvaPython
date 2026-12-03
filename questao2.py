#apresentação
print("Um programa para identificar o custo por pessoa para uma viagem para visitar o litoral.")
print()

#dados
valor_viagem = float(input("Insira o valor total da viagem: "))
participantes = int(input("Insira o número de pessoas que vão participar da viagem: "))

#processamento
valor_por_pessoa = valor_viagem / participantes

#saida
print()
print(f"O valor da viagem por participante é igual a {valor_por_pessoa:.2f} reais.")