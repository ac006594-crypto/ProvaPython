# Exercício 31: Calcula a distância máxima do horizonte de rádio (km) a partir da altura da antena (m).
import math

altura_antena = float(input("Digite a altura da antena em metros: "))
horizonte_de_radio = 4.12 * math.sqrt(altura_antena)
print(f"O horizonte de rádio teórico é de: {horizonte_de_radio:.2f} km")
