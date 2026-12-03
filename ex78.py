# Exercício 78: Menu interativo para cálculo da área da superfície de figuras geométricas usando funcoes_geometria.py.
from funcoes_geometria import (
    area_esfera,
    area_cone,
    area_cubo,
    area_prisma_regular,
    area_cilindro,
    area_piramide_quadrada,
)

while True:
    print("\n--- CÁLCULO DE ÁREA DA SUPERFÍCIE ---")
    print("1 - Esfera")
    print("2 - Cone")
    print("3 - Cubo")
    print("4 - Prisma regular")
    print("5 - Cilindro")
    print("6 - Pirâmide de base quadrada")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        r = float(input("Digite o raio (r): "))
        print(f"Área da superfície da esfera: {area_esfera(r):.4f}")
    elif opcao == "2":
        r = float(input("Digite o raio (r): "))
        h = float(input("Digite a altura (h): "))
        print(f"Área da superfície do cone: {area_cone(r, h):.4f}")
    elif opcao == "3":
        a = float(input("Digite o lado/aresta (a): "))
        print(f"Área da superfície do cubo: {area_cubo(a):.4f}")
    elif opcao == "4":
        l = float(input("Digite o comprimento (l): "))
        w = float(input("Digite a largura (w): "))
        h = float(input("Digite a altura (h): "))
        print(f"Área da superfície do prisma regular: {area_prisma_regular(l, w, h):.4f}")
    elif opcao == "5":
        r = float(input("Digite o raio (r): "))
        h = float(input("Digite a altura (h): "))
        print(f"Área da superfície do cilindro: {area_cilindro(r, h):.4f}")
    elif opcao == "6":
        a = float(input("Digite o lado da base quadrada (a): "))
        h = float(input("Digite a altura (h): "))
        print(f"Área da superfície da pirâmide: {area_piramide_quadrada(a, h):.4f}")
    elif opcao == "7" or opcao.lower() == "sair":
        print("Encerrando o programa...")
        break
    else:
        print("Opção inválida! Tente novamente.")
