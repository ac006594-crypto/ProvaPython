# Exercício 53: Calcula o peso cúbico de pacotes retangulares ou cilíndricos e define se o frete usa peso físico ou cúbico.
formato = input("Informe o formato do pacote (retangular ou cilindrico): ").strip().lower()
peso_fisico = float(input("Informe o peso físico da mercadoria (kg): "))

if formato == "retangular":
    altura = float(input("Informe a altura (cm): "))
    largura = float(input("Informe a largura (cm): "))
    comprimento = float(input("Informe o comprimento (cm): "))
    peso_cubico = (altura * largura * comprimento) / 6000
elif formato in ("cilindrico", "cilíndrico"):
    raio = float(input("Informe o raio (cm): "))
    comprimento = float(input("Informe o comprimento (cm): "))
    peso_cubico = (4 * (raio ** 2) * comprimento) / 6000
else:
    peso_cubico = None
    print("Formato de pacote inválido.")

if peso_cubico is not None:
    if peso_cubico > peso_fisico:
        print(f"Os custos serão calculados considerando-se o peso cúbico: {peso_cubico:.2f} kg")
    else:
        print("Os custos serão calculados considerando-se o peso físico.")
