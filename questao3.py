#apresentaçao
print("Um programa para calcular o valor da conta de energia elétrica com base no consumo>")
print()

#dados
consumo = float(input("Insira seu consumo de energia em kWh nesse mês: "))

#processamento
if consumo <= 150:
    valor_da_conta = consumo * 0.9568
    
elif consumo > 200:
    valor_da_conta = consumo * 1.0674
    
#saida
print()
print(f"O valor da sua conta de energia é igual a: {valor_da_conta:.2f} reais.")