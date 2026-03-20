preco_produto = []

print("Cadastro de Preços----------")

for i in range(5):
    preco = float(input(f"Digite o Preço do Produto #{i + 1}: R$: "))
    preco_produto.append(preco)

print("\n--- Tabela de Preços com Desconto de 10% ---")
for preco in preco_produto:
    desconto = preco * 0.10
    preco_final = preco - desconto
    print(f"Preço Original: R$ {preco:.2f} | Preço com Desconto: R$ {preco_final:.2f}")