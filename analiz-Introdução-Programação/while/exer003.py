senha_secreta = "root"
tentativas = 0

while tentativas < 3:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == senha_secreta:
        print("Acesso Permitido!")
        break
    else:
        print(f"Senha incorreta. (Tentativa {tentativas}/3)")

if tentativas == 3 and senha != senha_secreta:
    print("Conta bloqueada por excesso de tentativas.")
