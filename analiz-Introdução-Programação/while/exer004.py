estoque = 100

while True:
    print("1 - Adicionar")
    print("2 - Remover")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        qtd = int(input("Digite a quantidade a adicionar: "))
        estoque += qtd
        print(f"{qtd} unidades adicionadas. Estoque atual: {estoque}.")

    elif opcao == 2:
        qtd = int(input("Digite a quantidade a remover: "))

        if qtd <= estoque:
            estoque -= qtd
            print(f"{qtd} unidades removidas. Estoque atual: {estoque}.")
        else:
            print("Estoque insuficiente para essa remoção.")

    elif opcao == 0:
        print(f"Programa finalizado. Estoque final: {estoque} unidades.")
        break

    else:
        print("Opção inválida.")
