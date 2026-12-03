# Exercício 50: Solicita o ano de nascimento de uma pessoa e informa a qual geração ela pertence.
ano = int(input("Digite o ano de nascimento: "))

if ano < 1940:
    print("Sem classificação")
elif ano <= 1959:
    print("Geração Baby Boomer")
elif ano <= 1979:
    print("Geração X")
elif ano <= 1994:
    print("Geração Y")
elif ano <= 2009:
    print("Geração Z")
elif ano <= 2024:
    print("Geração Alpha")
else:
    print("Geração Beta")
