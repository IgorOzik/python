HORAS_TRABALHADAS = int(input("Quantas horas você trabalhou esse mês?: "))
PAGAMENTO = float(input("Quanto você recebe a hora?: "))
bruto = HORAS_TRABALHADAS * PAGAMENTO
print("Você ganhou R$", bruto, "esse mês")