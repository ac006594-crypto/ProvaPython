# Exercício 45: Classifica um atleta em sua categoria com base na idade informada.
idade = int(input("Digite a idade do atleta: "))

if idade <= 5:
    print("Categoria: Pré-mirim")
elif idade <= 7:
    print("Categoria: Mirim")
elif idade <= 11:
    print("Categoria: Infantil")
elif idade <= 15:
    print("Categoria: Infanto")
elif idade <= 17:
    print("Categoria: Juvenil")
else:
    print("Categoria: Adulto")
