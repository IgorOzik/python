destino = input("Digite o destino (Brasil/Exterior): ")

if destino == "Brasil":
    valor = float(input("Digite o valor da compra: "))

    if valor <= 100:
        print("Frete R$ 20")
    else:
        print("Frete Grátis")

elif destino == "Exterior":
    regiao = input("Digite a região (América do Sul/Outros): ")

    if regiao == "América do Sul":
        print("Frete R$ 50")
    else:
        print("Frete R$ 100")

else:
    print("Destino inválido")