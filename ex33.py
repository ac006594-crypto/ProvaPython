# Exercício 33: Converte a resistência (ohms) de um termístor NTC na temperatura equivalente em graus Celsius.
import math

R = float(input("Digite o valor da resistência do termístor (em ohms): "))

# Equação: TC = (298.15^-1 + 3950^-1 * log10(R / 10000))^-1 - 273.15
tc = ((298.15 ** -1) + (3950 ** -1) * math.log10(R / 10000)) ** -1 - 273.15
print(f"A temperatura equivalente é: {tc:.2f}°C")
