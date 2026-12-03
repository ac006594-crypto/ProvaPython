# Exercício 54: Calcula o valor mensal do plano de internet (300 Mbps ou 600 Mbps) com base nas opções de roteador ou fidelidade.
print("Planos disponíveis:")
print("1 - 300 Mbps (R$ 95,00 com roteador próprio | R$ 105,00 com roteador alugado)")
print("2 - 600 Mbps (R$ 120,00 com fidelidade | R$ 150,00 sem fidelidade)")

plano = input("Escolha o plano (1 para 300 Mbps / 2 para 600 Mbps): ").strip()

if plano == "1":
    roteador = input("Deseja alugar um roteador ou usar próprio? (alugado / proprio): ").strip().lower()
    if roteador == "alugado":
        valor = 105.00
    elif roteador in ("proprio", "próprio"):
        valor = 95.00
    else:
        valor = None
        print("Opção de roteador inválida.")
elif plano == "2":
    fidelidade = input("Deseja contratar fidelidade? (s / n): ").strip().lower()
    if fidelidade == "s":
        valor = 120.00
    elif fidelidade == "n":
        valor = 150.00
    else:
        valor = None
        print("Opção de fidelidade inválida.")
else:
    valor = None
    print("Plano inválido.")

if valor is not None:
    print(f"O valor mensal do plano será: R$ {valor:.2f}")
