VALOR_PEDIDO_CLIENTE = float(input("Digite o valor do pedido do cliente: R$ "))
FRETE_GRATIS = 50.0
if VALOR_PEDIDO_CLIENTE >= FRETE_GRATIS:
    print("Parabéns! Você ganhou Frete Grátis!")
else:
    print("Frete será cobrado normalmente.")