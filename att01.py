def define_nomes():
    nomes = {}

    for nome in ("Ana", "Bruno", "Camila", "Douglas", "Eduardo", "Fabiana",
                 "Gabriela", "Hugo", "Ivan", "João", "Kelly", "Luana", "Marcos",
                 "Nara", "Oscar", "Patrícia", "Quincas", "Rosana", "Sandro",
                 "Tamiris", "Ulisses", "Vânia", "Wanderléia", "Xuxa", "Ygor",
                 "Zélia"):
        nomes[nome[0]] = nome

    return nomes


def valida_opcao(nome, a_levar):
    return nome[0].upper() == a_levar[0].upper()


def principal():
    nomes = define_nomes()

    print("Iremos fazer um picnic.")
    print("Informe seu nome e o que você irá levar.")
    print()

    nome = input("Informe o seu nome (não use caracteres especiais): ").strip()

    if len(nome) == 0:
        print("Nome inválido")
        exit(1)

    if nome[0].upper() not in nomes.keys():
        print("Nome inválido")
        exit(1)

    while True:
        a_levar = input("O que você vai levar de lanche? ").strip()

        if len(a_levar) == 0:
            print("Desculpa, mas para poder participar você precisa levar alguma coisa.")
        else:
            if valida_opcao(nome, a_levar):
                print("Sua participação foi confirmada")
                print(f"Não esqueça de levar {a_levar}!")
                break
            else:
                print(f"Desculpa, mas você não pode levar {a_levar}")

                k = a_levar[0].upper()
                if k in nomes:
                    print(f"{nomes[k]} já está levando {a_levar}")
                else:
                    print(f"O pessoal não gosta de {a_levar}")

                print("Escolha outra coisa.")
                print()


principal()