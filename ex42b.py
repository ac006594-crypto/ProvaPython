# Exercício 42b: Calcula o valor da conta de água com base no consumo em litros (tarifa reduzida até 12000 litros).
consumo = float(input("Digite o consumo de água em litros: "))

if consumo <= 12000:
    valor_da_conta = consumo * 0.0052
else:
    valor_da_conta = consumo * 0.0073

print(f"Valor da conta de água: R$ {valor_da_conta:.2f}")
