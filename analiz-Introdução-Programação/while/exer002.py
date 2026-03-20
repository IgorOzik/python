senha_secreta = "Python123"

senha = input("Digite a senha: ")

while senha != senha_secreta:
    print("Senha Incorreta. Tente novamente.")
    senha = input("Digite a senha: ")

print("Acesso Permitido!")
