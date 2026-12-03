
# Abrindo e lendo o arquivo
with open('banco-temperaturas-julho.txt', 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()

# Quantidade total de linhas
total_linhas = len(linhas)

# Listas para armazenar as temperaturas e seus respectivos horários
temperaturas = []
registros = []

# Percorrendo cada linha do arquivo
for linha in linhas:
    linha = linha.strip()

    if linha:
        # Separando os dados da linha
        dados = linha.split()

        # Considerando que a temperatura é o último valor da linha
        temperatura = float(dados[-1])

        temperaturas.append(temperatura)
        registros.append((linha, temperatura))

# Calculando as informações
media = sum(temperaturas) / len(temperaturas)
temperatura_minima = min(temperaturas)
temperatura_maxima = max(temperaturas)

# Encontrando o primeiro registro da temperatura mínima
primeiro_registro = next(
    registro for registro in registros
    if registro[1] == temperatura_minima
)

# Exibindo os resultados
print("Total de linhas:", total_linhas)
print("Média das temperaturas:", round(media, 2))
print("Temperatura mínima:", temperatura_minima)
print("Temperatura máxima:", temperatura_maxima)
print("Primeiro registro da temperatura mínima:", primeiro_registro[0])
