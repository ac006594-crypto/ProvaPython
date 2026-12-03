# Exercício 51: Verifica os requisitos do serviço militar obrigatório com base no sexo e na idade.
sexo = input("Digite o sexo (M para masculino / F para feminino): ").strip().upper()
idade = int(input("Digite a idade: "))

if sexo == "F":
    print("Mulheres não precisam fazer o alistamento militar obrigatório")
elif sexo == "M":
    if idade == 18:
        print("Você deve fazer o alistamento militar neste ano")
    elif idade > 18:
        diferenca = idade - 18
        print(f"Você deve ter feito o alistamento militar há {diferenca} anos")
    else:
        diferenca = 18 - idade
        print(f"Você deverá fazer o alistamento militar daqui a {diferenca} anos")
else:
    print("Sexo inválido.")
