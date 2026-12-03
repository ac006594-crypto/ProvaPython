# Etapa 3 (Commit 3 - "Substitui média aritmética por média ponderada com pesos 2, 3 e 5."): Média ponderada.
n1 = float(input("Digite a nota da 1ª avaliação (peso 2): "))
n2 = float(input("Digite a nota da 2ª avaliação (peso 3): "))
n3 = float(input("Digite a nota da 3ª avaliação (peso 5): "))

media_ponderada = ((n1 * 2) + (n2 * 3) + (n3 * 5)) / 10
print(f"A média ponderada das avaliações é: {media_ponderada:.2f}")
