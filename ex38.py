# Exercício 38: Calcula o valor final da compra aplicando a idade do cliente como desconto percentual (limite máximo de 45%).
valor_compra = float(input("Digite o valor da compra: R$ "))
idade = int(input("Digite a idade do cliente: "))

percentual_desconto = min(idade, 45)
valor_final = valor_compra * (1 - percentual_desconto / 100)

print(f"Desconto aplicado: {percentual_desconto}%")
print(f"Valor final a pagar: R$ {valor_final:.2f}")
