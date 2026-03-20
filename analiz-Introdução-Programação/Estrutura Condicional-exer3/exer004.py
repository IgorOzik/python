idade = int(input("Qual a Sua Idade?: "))
tempoInvestimento = float(input("Qual Tempo pretende manter o investimento, em Anos?: "))
quedaMercado = input("Qual sua reação a uma queda de 20% no mercado? vendo tudo, vendo parte, mantenho, compro mais: ")

pontos = 0

if idade < 30:
    pontos += 10
    if tempoInvestimento < 2:
        pontos += 2
    elif tempoInvestimento >= 2 and tempoInvestimento < 10:
        pontos += 5
    else:
        pontos += 10
    if quedaMercado == "vendotudo":
        pontos += 0
    if quedaMercado == "vendoparte":
        pontos += 5
    elif quedaMercado == "mantenho":
        pontos += 10
    elif quedaMercado == "compromais":
        pontos += 15
elif idade > 30 and idade < 50:
    pontos += 5
    if tempoInvestimento < 2:
        pontos += 2
    elif tempoInvestimento >= 2 and tempoInvestimento < 10:
        pontos += 5
    else:
        pontos += 10
    if quedaMercado == "vendotudo":
        pontos += 0
    if quedaMercado == "vendoparte":
        pontos += 5
    elif quedaMercado == "mantenho":
        pontos += 10
    elif quedaMercado == "compromais":
        pontos += 15
else:
    pontos += 2
    if tempoInvestimento < 2:
        pontos += 2
    elif tempoInvestimento >= 2 and tempoInvestimento < 10:
        pontos += 5
    else:
        pontos += 10
    if quedaMercado == "vendotudo":
        pontos += 0
    if quedaMercado == "vendoparte":
        pontos += 5
    elif quedaMercado == "mantenho":
        pontos += 10
    elif quedaMercado == "compromais":
        pontos += 15

print(pontos)