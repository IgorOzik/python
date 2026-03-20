total = 0
quantidade = 0
maior = 0

while True:
    valor = float(input("Digite o valor da doação: "))

    if valor < 0:
        break

    total += valor
    quantidade += 1

    if valor > maior:
        maior = valor

if quantidade > 0:
    print(f"Valor total arrecadado: R$ {total:.2f}")
    print(f"Quantidade de doações: {quantidade}")
    print(f"Maior doação recebida: R$ {maior:.2f}")
else:
    print("Nenhuma doação foi registrada")
