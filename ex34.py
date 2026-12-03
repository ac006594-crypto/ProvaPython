# Exercício 34: Solicita o valor de uma compra e informa se o cliente ganhou R$ 15,00 de cashback (compras acima de R$ 200,00).
valor_compra = float(input("Digite o valor da compra: R$ "))

if valor_compra > 200.00:
    print("O cliente recebeu R$15,00 de cashback para usar na próxima compra")
