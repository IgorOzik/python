HORA_ATUAL = int(input("Digite a hora atual: "))
if 0 <= HORA_ATUAL < 12:
    print("Bom dia")
elif 12 <= HORA_ATUAL < 18:
    print("Boa Tarde")
elif 18 <= HORA_ATUAL <= 23:
    print("Boa Noite pai")
else:
    print("Hora inválida")