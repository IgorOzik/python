salario = float(input("Digite o salário: "))
parcela = float(input("Digite o valor da parcela: "))
anos = int(input("Digite o tempo de financiamento (em anos): "))

if parcela > salario * 0.30:
    print("Financiamento recusado")
else:
    if anos <= 10:
        print("Financiamento aprovado com juros de 10%")
    else:
        print("Financiamento aprovado com juros de 15%")
