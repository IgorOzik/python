valor_conta = float(input("Digite o Limite do Seu cartão: "))
dias_atraso = int (input ('Dias De Atraso Pagamento:' ))
multa = 12.10
valor_final = valor_conta + (dias_atraso * multa)
print(f"Valor Total A ser Pago R$: {valor_final:.2f}")