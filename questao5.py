#apresentaçao
print("Um programa para calcular o volume de 4 aquários.")
print()
#entrada de dados e processamento
for i in range(4):
    largura = float(input("Informe a largura do aquário em centímetros: "))
    altura = float(input("Informe a altura do aquário em centímetros: "))
    comprimento = float(input("Informe o comprimento do aquário em centímetros:"))
    
    volume = (largura * altura * comprimento) / 1000
    
    
#saida
    print()
    print(f"O volume do aquario em litros é igual a: {volume:.2f}.")
    print()
    