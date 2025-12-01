print("Informe a cor do semáforo a frente, sendo as opções: Vermelho, Amarelo ou Verde")
COR = input("COR: ").strip().lower()
if COR == "vermelho":
    print("Pare!")
elif COR == "amarelo":
    print("Atenção")
elif COR == "verde":
    print("Acelerar")
else:
    print("Sinal Inválido")