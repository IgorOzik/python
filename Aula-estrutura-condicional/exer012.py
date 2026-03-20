QUANTIDADE_VENDAS_FUNCIONARIO = int(input("Digite a quantidade de vendas realizadas por você no mês: "))
if QUANTIDADE_VENDAS_FUNCIONARIO < 10:
    print("Sem Prêmio")
elif 10 <= QUANTIDADE_VENDAS_FUNCIONARIO <= 50:
    print("Prêmio Bronze")
elif 50 < QUANTIDADE_VENDAS_FUNCIONARIO <= 100:
    print("Prêmio Prata")
elif QUANTIDADE_VENDAS_FUNCIONARIO > 100:
    print("Prêmio Ouro")