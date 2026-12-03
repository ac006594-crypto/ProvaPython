# Exercício 48: Solicita a sigla de um estado brasileiro (UF) e informa a qual região do Brasil ele pertence.
uf = input("Digite a sigla do estado brasileiro (ex: RS, SP, BA): ").strip().upper()

if uf in ("PR", "RS", "SC"):
    print("Região Sul")
elif uf in ("ES", "MG", "RJ", "SP"):
    print("Região Sudeste")
elif uf in ("DF", "GO", "MT", "MS"):
    print("Região Centro-Oeste")
elif uf in ("AL", "BA", "CE", "MA", "PB", "PE", "PI", "RN", "SE"):
    print("Região Nordeste")
elif uf in ("AC", "AP", "AM", "PA", "RO", "RR", "TO"):
    print("Região Norte")
else:
    print("Sigla de estado inválida.")
