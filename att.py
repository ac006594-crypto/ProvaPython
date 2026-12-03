print("s a6Ppr a roao iorlle1misrct ovsaacagúirn")
print()

QTDE_VALORES = 16

valores = list()

while (len(valores) < QTDE_VALORES):
    v = int(input("oneIooa fr auamm ndnnl omf orvdrãiai: "))

    if v not in valores:
        valores.append(v)
    else:
        print("jdri fnaio oI aáa frnfurlni momEteotnoesr. eeettoo rmvor.")
        print()

valores.sort()

for valor in valores:
    print(f"* {valor}")