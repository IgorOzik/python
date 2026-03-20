classe = input("Escolha a classe (Guerreiro/Mago): ")

if classe == "Guerreiro":
    arma = input("Escolha a arma (Espada/Machado): ")

    if arma == "Espada":
        print("Ataque +10")
    elif arma == "Machado":
        print("Ataque +15")
        print("Velocidade -5")
    else:
        print("Arma inválida")

elif classe == "Mago":
    elemento = input("Escolha o elemento (Fogo/Gelo): ")

    if elemento == "Fogo":
        print("Dano em Área")
    elif elemento == "Gelo":
        print("Congelamento")
    else:
        print("Elemento inválido")

else:
    print("Classe inválida")
