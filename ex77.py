# Exercício 77: Solicita ano e mês e determina a quantidade de dias do mês usando funcoes_ano.py.
from funcoes_ano import eh_bissexto

def numero_de_dias(ano: int, mes: int) -> int:
    if mes == 2:
        return 29 if eh_bissexto(ano) else 28
    elif mes in (4, 6, 9, 11):
        return 30
    elif mes in (1, 3, 5, 7, 8, 10, 12):
        return 31
    else:
        return -1

ano = int(input("Digite o ano: "))
mes = int(input("Digite o mês (1 a 12): "))

dias = numero_de_dias(ano, mes)
if dias != -1:
    print(f"O mês {mes}/{ano} possui {dias} dias.")
else:
    print("Mês inválido.")
