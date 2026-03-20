#Entrada
CONTA = float(input("Quanto Você Pagou na sua conta?: "))
PORCENTAGEM = float(input("Quantos Porcento deseja dar de gorgeta?: "))
#Processamento
gorjeta = CONTA * (PORCENTAGEM / 100)
total = CONTA + gorjeta
#Saida
print(f"Gorjeta: R$ {gorjeta:.2f}")
print(f"Total a pagar: R$ {total:.2f}")