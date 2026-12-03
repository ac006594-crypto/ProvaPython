# Exercício 55: Calcula o valor mensal do plano de celular (Básico ou Completo) de acordo com os adicionais escolhidos.
print("Planos de celular disponíveis:")
print("1 - Plano Básico (R$ 60,00 - 20GB, ligações ilimitadas, 200 SMS | + SMS ilimitado: R$ 70,00)")
print("2 - Plano Completo (R$ 95,00 - 50GB, ligações e SMS ilimitados | + Roaming internacional: R$ 125,00)")

plano = input("Escolha o plano (1 para Básico / 2 para Completo): ").strip()

if plano == "1":
    sms_ilimitado = input("Deseja adicionar SMS ilimitado? (s / n): ").strip().lower()
    if sms_ilimitado == "s":
        valor = 70.00
    elif sms_ilimitado == "n":
        valor = 60.00
    else:
        valor = None
        print("Opção de adicional inválida.")
elif plano == "2":
    roaming = input("Deseja adicionar roaming internacional em todos os países? (s / n): ").strip().lower()
    if roaming == "s":
        valor = 125.00
    elif roaming == "n":
        valor = 95.00
    else:
        valor = None
        print("Opção de adicional inválida.")
else:
    valor = None
    print("Plano inválido.")

if valor is not None:
    print(f"O valor mensal do plano será: R$ {valor:.2f}")
