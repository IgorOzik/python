#Entrada
salario = float(input("Digite o salário de um funcionário: "))

#Processamento
if salario > 1000:
    print(f"Seu salario é de R$ {salario:.2f} e você deve pagar " , salario * 0.17 , " de imposto.")
if salario <= 1000:
    print(f"Seu salario é de R$ {salario:.2f} e você deve pagar " , salario * 0.08 , " de imposto.")