# Exercício 76: Solicita um ano e verifica se ele é bissexto importando eh_bissexto de funcoes_ano.py.
from funcoes_ano import eh_bissexto

ano = int(input("Digite o ano: "))

if eh_bissexto(ano):
    print(f"O ano {ano} é bissexto")
else:
    print(f"O ano {ano} não é bissexto")
