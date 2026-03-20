TIME_A = int(input("Quantidade de Gols marcado pelo time A: "))
TIME_B = int(input("Quantidade de Goles marcado pelo time B: "))
if TIME_A > TIME_B:
    print("Vitória do Time A")
elif TIME_A < TIME_B:
    print("Vitória do Time B")
elif TIME_A == TIME_B:
    print("Empate")
    