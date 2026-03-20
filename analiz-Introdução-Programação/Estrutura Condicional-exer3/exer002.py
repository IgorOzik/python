print("Bem vindos a companhia área Viagem Segura. Categorias disponiveis, Prata, Ouro, Diamante e Nenhuma")
print("A primeira mala de até 23kg é gratuita. A segunda custa R$ 120,00.")

#entrada
quantidadeMalas = int(input("Porfavor, Digite a quantidade de malas que você deseja despachar (1 ou 2): "))
CategoriaCliente = input("Agora infome a sua categoria: ").lower().strip()

# Regra e Calculo
primeira_mala = 0
segunda_mala = 120

# se for uma mala, custo 0
if quantidadeMalas == 1:
    if CategoriaCliente == "nenhuma":
        print("Custo da bagagem: R$ 0.00")
# se for duas malas sem categoria
elif quantidadeMalas == 2:
    if CategoriaCliente == "nenhuma":
        print("Custo da bagagem: R$ 120.00")
# se for duas malas com categoria de prata
elif quantidadeMalas == 2:
    if CategoriaCliente =="prata":
        print("Custo da bagagem: R$ 60.00")
# se for duas malas com categoria ouro e diamante
elif quantidadeMalas == 2:
    if CategoriaCliente == "ouro" or CategoriaCliente == "diamante":
        print("Custo da bagagem: R$ 0.00")
#errado
elif quantidadeMalas > 2 or quantidadeMalas < 1:
    if CategoriaCliente != "nenhuma" or CategoriaCliente != "prata" or CategoriaCliente != "ouro" or CategoriaCliente != "diamante":
        print("Número de malas ou categoria inválido para esta simulação.")