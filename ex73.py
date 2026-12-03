# Exercício 73: Calcula a temperatura do café na xícara após o instante i utilizando uma função e a constante e.
import math

def calcular_temp_cafe(temp_cafeteira, temp_ambiente, i):
    return (temp_cafeteira - temp_ambiente) * (math.e ** (-0.08 * i)) + temp_ambiente

temp_ambiente = float(input("Digite a temperatura ambiente (°C): "))
temp_cafeteira = float(input("Digite a temperatura do café ao sair da cafeteira (°C): "))
i = float(input("Digite o tempo parado na xícara (instante i): "))

temp_final = calcular_temp_cafe(temp_cafeteira, temp_ambiente, i)
print(f"A temperatura do café na xícara após {i} unidades de tempo será: {temp_final:.2f}°C")
