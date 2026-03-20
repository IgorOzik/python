bateria = 100
acoes = 0

while bateria > 0:
    acao = input("Digite a ação (usar/carregar): ")
    porcentagem = int(input("Digite a porcentagem: "))

    if acao == "usar":
        bateria -= porcentagem
    elif acao == "carregar":
        bateria += porcentagem
        if bateria > 100:
            bateria = 100
    else:
        print("Ação inválida")
        continue

    acoes += 1
    print(f"Bateria: {bateria}%")

# ajuste final
if bateria < 0:
    bateria = 0

print(f"Bateria final: {bateria}%")
print("O celular descarregou!")
print(f"Total de ações realizadas antes de descarregar: {acoes}")
