conta_reais = float(input("Digite o Limite do Seu Cartão em Reais R$: "))
dolar = float(input("Quantidade de Dolares gastos: "))
CLUBE_PONTOS_R = int(conta_reais * 2)
CLUBE_PONTOS_D = int(dolar * 5)
PONTOS_TOTAIS = CLUBE_PONTOS_D + CLUBE_PONTOS_R
print("Quantidade de Pontos em Reais:",CLUBE_PONTOS_R, " e Quantidade de Pontos em Doláres: ", CLUBE_PONTOS_D, "Quantidade de Pontos totais em Reais e Doláres: ", PONTOS_TOTAIS)