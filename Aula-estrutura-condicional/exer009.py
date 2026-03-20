LITROS_TANQUE = int(input("Capacidade do tanque de combustível em Litros: "))
CAPACIDADE_MAX = 50
if LITROS_TANQUE > CAPACIDADE_MAX:
    print("Capacidade do tanque excede o máximo permitido de 50 Litros.")
elif LITROS_TANQUE < 5:
    print("Reserva")
elif LITROS_TANQUE <= 15:
    print("Nível Baixo")
elif LITROS_TANQUE > 15:
    print("Nível Normal")