# Exercício 46: Calcula o percentual de acertos de um aluno em uma avaliação e exibe a mensagem correspondente.
total_questoes = int(input("Digite a quantidade total de questões: "))
acertos = int(input("Digite a quantidade de questões acertadas: "))

percentual = (acertos / total_questoes) * 100
print(f"Percentual de acertos: {percentual:.1f}%")

if percentual >= 80:
    print("Parabéns!")
elif percentual >= 70:
    print("Você foi bem, mas estude mais.")
elif percentual >= 50:
    print("Você precisa estudar mais!")
else:
    print("Você precisa estudar BEM mais!")
