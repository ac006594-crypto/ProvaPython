#apresentação
print("Um programa para verificar se uma pessoa pode assistir ou não a um filme de acordo com a sua idade.")
print()

#dados
nascimento = int(input("informe seu ano de nascimento: "))
print()

#processamento e saida
idade = 2026 - nascimento

if idade >= 16:
    print("Você pode assistir ao  filme.")
    
else:
    print("Você não pode assistir ao filme pois tem menos de 16 anos.")
    
    