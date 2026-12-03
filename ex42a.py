# Exercício 42a: Calcula o valor da conta de energia elétrica com base no consumo em kWh (tarifa reduzida até 150kWh).
consumo = float(input("Digite o consumo de energia em kWh: "))

if consumo <= 150:
    valor_da_conta = consumo * 0.9568
else:
    valor_da_conta = consumo * 1.0674

print(f"Valor da conta de energia: R$ {valor_da_conta:.2f}")
