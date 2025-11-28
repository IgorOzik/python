distância = float(input("distância em km: "))
consumo = float(input("consumo médio km/l: "))
preço = float(input("Preço combustível por litros: "))
total = (distância / consumo) * preço
print("Gasto total R$:", total)