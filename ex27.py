# Exercício 27: Converte uma distância em km para milhas terrestres e milhas náuticas (5 casas decimais).
distancia_km = float(input("Digite a distância em quilômetros (km): "))
milhas_terrestres = distancia_km / 1.609344
milhas_nauticas = distancia_km / 1.852
print(f"Distância em milhas terrestres: {milhas_terrestres:.5f}")
print(f"Distância em milhas náuticas/aéreas: {milhas_nauticas:.5f}")
