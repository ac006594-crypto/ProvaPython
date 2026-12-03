# Exercício 43a: Solicita o ano de nascimento, calcula a idade em 2026 e informa se a pessoa pode assistir ao filme (16+ anos).
ano_nascimento = int(input("Digite o ano de nascimento: "))
idade = 2026 - ano_nascimento

if idade >= 16:
    print("A pessoa pode assistir o filme.")
else:
    print("A pessoa não pode assistir o filme.")
