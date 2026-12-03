# Exercício 43b: Solicita o ano de nascimento, calcula a idade em 2026 e informa se a pessoa já pode votar (16+ anos).
ano_nascimento = int(input("Digite o ano de nascimento: "))
idade = 2026 - ano_nascimento

if idade >= 16:
    print("A pessoa pode votar.")
else:
    print("A pessoa não pode votar.")
