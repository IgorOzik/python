genero = input("Digite o gênero (M/F): ")
peso = float(input("Digite o peso em kg: "))

if genero == "M":
    if peso <= 70:
        print("Peso Leve")
    else:
        print("Peso Pesado")
elif genero == "F":
    if peso <= 60:
        print("Peso Leve")
    else:
        print("Peso Pesado")
else:
    print("Gênero inválido")
