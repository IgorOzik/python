saldo = 2500.00

while saldo > 0:
    saque = float(input("Digite o valor do saque: "))

    if saque <= saldo:
        saldo -= saque

        if saldo == 0:
            print(f"Saldo atual: R$ {saldo:.2f}. Fim das operações.")
        else:
            print(f"Saldo atual: R$ {saldo:.2f}")
    else:
        print(f"Saldo insuficiente para este saque. Saldo atual: R$ {saldo:.2f}")
