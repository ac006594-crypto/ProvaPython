# Exercício 57: Calcula a área de vários círculos e pergunta ao usuário se deseja continuar a cada execução.
import math

continuar = "s"
while continuar == "s":
    raio = float(input("Digite o raio do círculo: "))
    area = math.pi * (raio ** 2)
    print(f"A área do círculo é: {area:.4f}")
    continuar = input("Deseja calcular novamente? (s/n): ").strip().lower()
