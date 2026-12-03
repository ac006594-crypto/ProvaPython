# Exercício 39: Calcula o valor final da compra aplicando 3% de desconto para pagamento em dinheiro (1) ou valor normal no cartão (2).
valor_compra = float(input("Digite o valor da compra: R$ "))
pagamento = int(input("Meio de pagamento (1 = dinheiro | 2 = cartão): "))

if pagamento == 1:
    valor_final = valor_compra * 0.97
else:
    valor_final = valor_compra

print(f"Valor final a pagar: R$ {valor_final:.2f}")
