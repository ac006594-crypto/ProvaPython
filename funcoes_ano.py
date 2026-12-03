# Módulo auxiliar (Questão 76 e 77): Contém a função que verifica se um ano é bissexto.
def eh_bissexto(ano: int) -> bool:
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
