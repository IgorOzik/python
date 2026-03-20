cupom1 = "PROMO10"
cupom2 = "DESC20"
tentativas = 0
while tentativas < 3:
    tentativas += 1
    cupom = input("Digite um cupom")
    if cupom == cupom1 or cupom == cupom2:
        print("Parabéns você conseguiu um cupom")
        break
else:
    print("Você não possui um cupom válido.")