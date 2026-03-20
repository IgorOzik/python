meta = 1500.00
saldo = 200.00
meses = 0

while saldo < meta:
    deposito = float(input("Digite o valor do depósito do mês: "))
    saldo += deposito
    meses += 1
    print(f"Novo saldo: R$ {saldo:.2f}")

print("Parabéns! Você atingiu sua meta!")
print(f"Valor total guardado: R$ {saldo:.2f}")
print(f"Você levou {meses} meses para atingir a meta.")
