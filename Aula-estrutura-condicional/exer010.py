VALOR_PH_AGUA = int(input("Digite o valor pH da água: "))
if VALOR_PH_AGUA < 0 or VALOR_PH_AGUA > 14:
    print("Valor Inválido")
elif VALOR_PH_AGUA < 7:
    print("Solução Ácida")
elif VALOR_PH_AGUA == 7:
    print("Solução Neutra")
elif VALOR_PH_AGUA > 7:
    print("Solução Básica")