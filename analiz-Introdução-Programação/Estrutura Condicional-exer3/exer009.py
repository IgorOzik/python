temperatura = float(input("Digite a temperatura (°C): "))

if temperatura > 30:
    umidade = float(input("Digite a umidade (%): "))

    if umidade < 40:
        print("Resfriamento + Umidificação Intensa")
    else:
        print("Ventilação Forçada")

elif temperatura >= 15 and temperatura <= 30:
    print("Clima Ideal. Manter estado atual.")

else:  # temperatura < 15
    sol = input("Há luz solar? (s/n): ")

    if sol == "s":
        print("Abrir Teto para Aquecimento Natural")
    else:
        print("Aquecedor Elétrico")
