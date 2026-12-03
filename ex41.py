# Exercício 41: Calcula a conta mensal de internet (R$ 55,00 até 100GB + R$ 5,00 por GB excedente).
consumo_gb = float(input("Digite o consumo mensal em GB: "))

if consumo_gb > 100:
    excedente = consumo_gb - 100
    total = 55.00 + (excedente * 5.00)
else:
    total = 55.00

print(f"Valor total a ser pago: R$ {total:.2f}")
