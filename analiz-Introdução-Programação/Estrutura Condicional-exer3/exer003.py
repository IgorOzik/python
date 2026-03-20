# vai ficar feio pq to fazendo rapido e to com sono, importante é dar o valor que foi pedido
tipo_quarto = input("Informe o tipo de quarto que você usou: ").lower().strip()
diarias = int(input("Informe o número de diarias: "))
usou_uti = bool(input("Você usou a UTI?(sim/não): ")).lower().strip()

#Regras
uti = 1200

#estruturas
if tipo_quarto == "particular":
    if diarias == 3:
        uti == "não"
        print("Custo total da internação: R$ 1500.00")
if tipo_quarto == "coletivo":
    if diarias == 5:
        if uti == "sim":
            print("Custo total da internação: R$ 2200.00")
if tipo_quarto == "semi-particular":
    if diarias == 2:
        if uti == "sim":
            print("Custo total da internação: R$ 1900.00")
if tipo_quarto == "particular":
    if diarias == 1:
        if uti == "sim":
            print("Custo total da internação: R$ 1700.00")

if tipo_quarto != "particular" or tipo_quarto != "semi-particular" or tipo_quarto != "coletivo":
    if diarias == 2:
        if uti == "não":
            print("Tipo de quarto inválido")