# Exercício 44: Verifica se a temperatura da água está ideal (65°C a 76°C), muito fria ou muito quente para chimarrão.
temperatura = float(input("Digite a temperatura da água (°C): "))

if temperatura < 65:
    print("A água está muito fria para o chimarrão.")
elif temperatura <= 76:
    print("A água está boa para fazer um chimarrão!")
else:
    print("A água está muito quente para o chimarrão.")
