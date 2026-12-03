# Exercício 68: Solicita duas temperaturas em graus Celsius e converte para Fahrenheit utilizando uma função.
def celsius_para_fahrenheit(c):
    return (9 * c + 160) / 5

for i in range(2):
    c = float(input(f"Digite a {i+1}ª temperatura em graus Celsius: "))
    f = celsius_para_fahrenheit(c)
    print(f"Temperatura equivalente em Fahrenheit: {f:.2f}°F")
