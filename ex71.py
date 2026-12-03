# Exercício 71: Solicita a idade de 3 atletas e determina a categoria (baseada na questão 45) usando uma função.
def obter_categoria(idade):
    if idade <= 5:
        return "Pré-mirim"
    elif idade <= 7:
        return "Mirim"
    elif idade <= 11:
        return "Infantil"
    elif idade <= 15:
        return "Infanto"
    elif idade <= 17:
        return "Juvenil"
    else:
        return "Adulto"

for i in range(3):
    idade = int(input(f"Digite a idade do {i+1}º atleta: "))
    categoria = obter_categoria(idade)
    print(f"Categoria do {i+1}º atleta: {categoria}")
