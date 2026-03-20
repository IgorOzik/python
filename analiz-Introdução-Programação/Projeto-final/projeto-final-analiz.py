# ============================================================
#         SISTEMA DE BIBLIOTECA PESSOAL
# ============================================================

# Nome do arquivo onde os dados ficam salvos
ARQUIVO_LIVROS = "livros.txt"


# ─────────────────────────────────────────
#  SALVAR E CARREGAR
# ─────────────────────────────────────────

# "def" cria uma função com nome. "livros" é o parâmetro (dado que ela recebe).
def salvar_livros(livros):
    # Abre o arquivo para escrita ("w"). Se não existir, cria. Se existir, apaga e reescreve.
    arquivo = open(ARQUIVO_LIVROS, "w", encoding="utf-8")

    # Percorre cada livro da lista principal
    for livro in livros:
        # Cada livro é uma lista com 5 posições:
        # livro[0]=título, livro[1]=autor, livro[2]=gênero, livro[3]=ano, livro[4]=status
        # Junta tudo numa string separada por | para salvar no arquivo
        linha = livro[0] + "|" + livro[1] + "|" + livro[2] + "|" + livro[3] + "|" + livro[4]
        arquivo.write(linha + "\n")  # "\n" pula para a próxima linha no arquivo

    arquivo.close()  # Sempre fechar o arquivo após usar


def carregar_livros():
    # Começa com lista vazia. Se o arquivo não existir, retorna ela assim.
    livros = []

    # "try" tenta executar o bloco abaixo
    try:
        # Abre o arquivo para leitura ("r")
        arquivo = open(ARQUIVO_LIVROS, "r", encoding="utf-8")

        # Lê linha por linha do arquivo
        for linha in arquivo:
            linha = linha.strip()  # Remove o \n do final da linha

            if linha != "":  # Ignora linhas em branco
                # Divide a linha pelo | e cria uma lista com as 5 partes
                partes = linha.split("|")

                if len(partes) == 5:  # Só adiciona se tiver exatamente 5 campos
                    livros.append(partes)  # Adiciona o livro na lista principal

        arquivo.close()

    # Se o arquivo não existir ainda, "except" captura o erro e evita que o programa trave
    except FileNotFoundError:
        pass  # "pass" = não faz nada aqui. Retornará a lista vazia normalmente.

    # "return" devolve a lista para quem chamou a função
    return livros


# ─────────────────────────────────────────
#  EXIBIÇÃO
# ─────────────────────────────────────────

def cabecalho(titulo):
    # Exibe uma linha decorativa com o título da seção
    print("\n" + "=" * 50)
    print("  " + titulo.upper())  # .upper() deixa o texto em maiúsculas
    print("=" * 50)


def exibir_livro(livro, numero):
    # Exibe os dados de um único livro formatado
    # f"..." é uma f-string: permite colocar variáveis dentro do texto com {}
    print(f"\n  [{numero}] {livro[0]}")
    print(f"      Autor   : {livro[1]}")
    print(f"      Gênero  : {livro[2]}")
    print(f"      Ano     : {livro[3]}")
    print(f"      Status  : {livro[4]}")
    print("      " + "-" * 35)


def exibir_todos(livros):
    # len() retorna o tamanho da lista. Se for 0, não há livros.
    if len(livros) == 0:
        print("\n  Nenhum livro cadastrado ainda.")
        return  # Sai da função sem fazer mais nada

    numero = 1
    for livro in livros:
        exibir_livro(livro, numero)
        numero = numero + 1


# ─────────────────────────────────────────
#  VALIDAÇÕES
# ─────────────────────────────────────────

def validar_ano(ano_str):
    # .isdigit() verifica se todos os caracteres são números
    if not ano_str.isdigit():
        return False  # Devolve False se não for número

    ano = int(ano_str)  # Converte texto para número inteiro

    if ano < 1000 or ano > 2100:
        return False

    return True  # Devolve True se passou por todas as verificações


def titulo_existe(livros, titulo, indice_ignorar=-1):
    # Verifica se já há um livro com esse título (evita duplicatas)
    # "indice_ignorar" é usado ao editar: ignora o próprio livro sendo editado
    i = 0
    for livro in livros:
        # .lower() converte para minúsculas para comparar sem diferenciar maiúsculas
        if livro[0].lower() == titulo.lower() and i != indice_ignorar:
            return True  # Título já existe
        i = i + 1
    return False  # Título disponível


# ─────────────────────────────────────────
#  CADASTRAR
# ─────────────────────────────────────────

def cadastrar_livro(livros):
    cabecalho("Cadastrar Livro")

    # input() exibe uma mensagem e aguarda o usuário digitar
    # .strip() remove espaços acidentais no início/fim do que foi digitado
    titulo = input("\n  Título     : ").strip()
    if titulo == "":
        print("  ❌ Título não pode ser vazio.")
        return  # Sai da função se o título estiver vazio

    if titulo_existe(livros, titulo):
        print("  ❌ Já existe um livro com esse título.")
        return

    autor = input("  Autor      : ").strip()
    if autor == "":
        print("  ❌ Autor não pode ser vazio.")
        return

    genero = input("  Gênero     : ").strip()
    if genero == "":
        print("  ❌ Gênero não pode ser vazio.")
        return

    ano = input("  Ano        : ").strip()
    if not validar_ano(ano):
        print("  ❌ Ano inválido. Digite um número entre 1000 e 2100.")
        return

    print("  Status: (1) Lido  (2) Lendo  (3) Não lido")
    opcao_status = input("  Escolha    : ").strip()

    if opcao_status == "1":
        status = "Lido"
    elif opcao_status == "2":
        status = "Lendo"
    elif opcao_status == "3":
        status = "Não lido"
    else:
        print("  ❌ Opção de status inválida.")
        return

    # Cria o livro como uma lista de 5 elementos
    novo_livro = [titulo, autor, genero, ano, status]

    # .append() adiciona o livro no final da lista principal
    livros.append(novo_livro)

    # Salva tudo no arquivo imediatamente
    salvar_livros(livros)
    print("\n  ✅ Livro cadastrado com sucesso!")


# ─────────────────────────────────────────
#  CONSULTAR
# ─────────────────────────────────────────

def consultar_livros(livros):
    cabecalho("Consultar Livros")

    if len(livros) == 0:
        print("\n  Nenhum livro cadastrado ainda.")
        return

    print("\n  1. Ver todos os livros")
    print("  2. Buscar por título")
    print("  3. Buscar por autor")
    print("  4. Filtrar por status")
    print("  5. Filtrar por gênero")
    opcao = input("\n  Opção: ").strip()

    if opcao == "1":
        cabecalho("Todos os Livros")
        exibir_todos(livros)

    elif opcao == "2":
        termo = input("\n  Digite o título (ou parte): ").strip().lower()
        encontrados = []  # Lista auxiliar para guardar resultados

        for livro in livros:
            # "in" verifica se o termo está contido no título
            if termo in livro[0].lower():
                encontrados.append(livro)

        if len(encontrados) == 0:
            print("  Nenhum livro encontrado.")
        else:
            cabecalho("Resultado da Busca")
            numero = 1
            for livro in encontrados:
                exibir_livro(livro, numero)
                numero = numero + 1

    elif opcao == "3":
        termo = input("\n  Digite o autor (ou parte): ").strip().lower()
        encontrados = []

        for livro in livros:
            if termo in livro[1].lower():
                encontrados.append(livro)

        if len(encontrados) == 0:
            print("  Nenhum livro encontrado.")
        else:
            cabecalho("Resultado da Busca")
            numero = 1
            for livro in encontrados:
                exibir_livro(livro, numero)
                numero = numero + 1

    elif opcao == "4":
        print("\n  Status: (1) Lido  (2) Lendo  (3) Não lido")
        opcao_status = input("  Escolha: ").strip()

        if opcao_status == "1":
            filtro = "lido"
        elif opcao_status == "2":
            filtro = "lendo"
        elif opcao_status == "3":
            filtro = "não lido"
        else:
            print("  ❌ Opção inválida.")
            return

        encontrados = []
        for livro in livros:
            if livro[4].lower() == filtro:
                encontrados.append(livro)

        if len(encontrados) == 0:
            print("  Nenhum livro com esse status.")
        else:
            cabecalho("Resultado do Filtro")
            numero = 1
            for livro in encontrados:
                exibir_livro(livro, numero)
                numero = numero + 1

    elif opcao == "5":
        termo = input("\n  Digite o gênero (ou parte): ").strip().lower()
        encontrados = []

        for livro in livros:
            if termo in livro[2].lower():
                encontrados.append(livro)

        if len(encontrados) == 0:
            print("  Nenhum livro encontrado.")
        else:
            cabecalho("Resultado do Filtro")
            numero = 1
            for livro in encontrados:
                exibir_livro(livro, numero)
                numero = numero + 1

    else:
        print("  ❌ Opção inválida.")


# ─────────────────────────────────────────
#  ATUALIZAR
# ─────────────────────────────────────────

def atualizar_livro(livros):
    cabecalho("Atualizar Livro")

    if len(livros) == 0:
        print("\n  Nenhum livro cadastrado ainda.")
        return

    exibir_todos(livros)
    entrada = input("\n  Digite o número do livro a atualizar (0 para cancelar): ").strip()

    # .isdigit() garante que o usuário digitou um número, não uma letra
    if not entrada.isdigit():
        print("  ❌ Entrada inválida.")
        return

    numero = int(entrada)

    if numero == 0:
        return  # Usuário cancelou

    if numero < 1 or numero > len(livros):
        print("  ❌ Número fora do intervalo.")
        return

    # Lista começa em índice 0, mas o menu mostra a partir de 1
    indice = numero - 1
    livro = livros[indice]  # Acessa o livro pelo índice

    print(f"\n  Editando: {livro[0]}")
    print("  (Pressione ENTER para manter o valor atual)\n")

    novo_titulo = input(f"  Título [{livro[0]}]: ").strip()
    if novo_titulo == "":
        novo_titulo = livro[0]  # Mantém o valor atual
    elif titulo_existe(livros, novo_titulo, indice):
        print("  ❌ Já existe outro livro com esse título.")
        return

    novo_autor = input(f"  Autor [{livro[1]}]: ").strip()
    if novo_autor == "":
        novo_autor = livro[1]

    novo_genero = input(f"  Gênero [{livro[2]}]: ").strip()
    if novo_genero == "":
        novo_genero = livro[2]

    novo_ano = input(f"  Ano [{livro[3]}]: ").strip()
    if novo_ano == "":
        novo_ano = livro[3]
    elif not validar_ano(novo_ano):
        print("  ❌ Ano inválido.")
        return

    print(f"  Status atual: {livro[4]}")
    print("  Novo status: (1) Lido  (2) Lendo  (3) Não lido  (ENTER = manter)")
    opcao_status = input("  Escolha: ").strip()

    if opcao_status == "1":
        novo_status = "Lido"
    elif opcao_status == "2":
        novo_status = "Lendo"
    elif opcao_status == "3":
        novo_status = "Não lido"
    elif opcao_status == "":
        novo_status = livro[4]
    else:
        print("  ❌ Opção de status inválida.")
        return

    # Substitui o livro antigo pelo novo na mesma posição da lista
    livros[indice] = [novo_titulo, novo_autor, novo_genero, novo_ano, novo_status]
    salvar_livros(livros)
    print("\n  ✅ Livro atualizado com sucesso!")


# ─────────────────────────────────────────
#  REMOVER
# ─────────────────────────────────────────

def remover_livro(livros):
    cabecalho("Remover Livro")

    if len(livros) == 0:
        print("\n  Nenhum livro cadastrado ainda.")
        return

    exibir_todos(livros)
    entrada = input("\n  Digite o número do livro a remover (0 para cancelar): ").strip()

    if not entrada.isdigit():
        print("  ❌ Entrada inválida.")
        return

    numero = int(entrada)

    if numero == 0:
        return

    if numero < 1 or numero > len(livros):
        print("  ❌ Número fora do intervalo.")
        return

    indice = numero - 1
    titulo_removido = livros[indice][0]
    confirmacao = input(f"\n  Confirmar remoção de '{titulo_removido}'? (s/n): ").strip().lower()

    if confirmacao == "s":
        # .pop(indice) remove o elemento na posição indicada da lista
        livros.pop(indice)
        salvar_livros(livros)
        print("\n  ✅ Livro removido com sucesso!")
    else:
        print("  Remoção cancelada.")


# ─────────────────────────────────────────
#  ESTATÍSTICAS
# ─────────────────────────────────────────

def exibir_estatisticas(livros):
    cabecalho("Estatísticas da Biblioteca")

    total = len(livros)  # Total de livros na lista

    if total == 0:
        print("\n  Nenhum livro cadastrado ainda.")
        return

    # Contadores iniciam em zero e aumentam conforme percorremos a lista
    lidos = 0
    lendo = 0
    nao_lidos = 0

    for livro in livros:
        if livro[4].lower() == "lido":
            lidos = lidos + 1
        elif livro[4].lower() == "lendo":
            lendo = lendo + 1
        else:
            nao_lidos = nao_lidos + 1

    # Calcula percentual de cada status
    # round() arredonda para 1 casa decimal
    perc_lidos    = round((lidos / total) * 100, 1)
    perc_lendo    = round((lendo / total) * 100, 1)
    perc_nao_lidos = round((nao_lidos / total) * 100, 1)

    # Coleta gêneros sem repetição
    generos = []
    for livro in livros:
        genero = livro[2].lower()
        if genero not in generos:  # Só adiciona se ainda não estiver na lista
            generos.append(genero)

    # Coleta autores sem repetição
    autores = []
    for livro in livros:
        autor = livro[1].lower()
        if autor not in autores:
            autores.append(autor)

    # Coleta os anos para calcular o mais antigo e o mais recente
    anos = []
    for livro in livros:
        if livro[3].isdigit():
            anos.append(int(livro[3]))

    print(f"\n  Total de livros    : {total}")
    print(f"  Lidos              : {lidos} ({perc_lidos}%)")
    print(f"  Lendo              : {lendo} ({perc_lendo}%)")
    print(f"  Não lidos          : {nao_lidos} ({perc_nao_lidos}%)")
    print(f"  Gêneros diferentes : {len(generos)}")
    print(f"  Autores diferentes : {len(autores)}")

    if len(anos) > 0:
        # min() e max() retornam o menor e maior valor da lista
        print(f"  Livro mais antigo  : {min(anos)}")
        print(f"  Livro mais recente : {max(anos)}")


# ─────────────────────────────────────────
#  MENU PRINCIPAL
# ─────────────────────────────────────────

def menu_principal():
    # Exibe as opções e retorna o que o usuário digitou
    print("\n" + "=" * 50)
    print("       BIBLIOTECA PESSOAL 📚")
    print("=" * 50)
    print("  1. Cadastrar livro")
    print("  2. Consultar livros")
    print("  3. Atualizar livro")
    print("  4. Remover livro")
    print("  5. Estatísticas")
    print("  0. Sair")
    print("=" * 50)
    return input("  Opção: ").strip()


# ─────────────────────────────────────────
#  FUNÇÃO PRINCIPAL
# ─────────────────────────────────────────

def main():
    print("\n  Carregando dados...")
    livros = carregar_livros()  # Carrega os livros salvos ao iniciar
    print(f"  {len(livros)} livro(s) carregado(s).")

    # "while True" = loop infinito. Só para quando o usuário digitar 0 (break)
    while True:
        opcao = menu_principal()

        if opcao == "1":
            cadastrar_livro(livros)
        elif opcao == "2":
            consultar_livros(livros)
        elif opcao == "3":
            atualizar_livro(livros)
        elif opcao == "4":
            remover_livro(livros)
        elif opcao == "5":
            exibir_estatisticas(livros)
        elif opcao == "0":
            print("\n  Até logo! 👋\n")
            break  # "break" encerra o while True
        else:
            print("\n  ❌ Opção inválida. Tente novamente.")

        # Pausa antes de voltar ao menu, para o usuário ler o resultado
        input("\n  Pressione ENTER para continuar...")


# Chama a função principal para iniciar o programa
main()
