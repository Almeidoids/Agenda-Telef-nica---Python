import os # Impota a biblioteca "os" para checar se  arquivo existe

ARQUIVO = "agenda.txt" # Nme do arquivo TXT que armazena os contatos
                       # (Cada linha = "nome, telefonee")

# -----------------------------
# Funções utilitárias
# -----------------------------

def _normaliza_texto(txt): # Função interna para remover esaços extras
    return txt.strip() # Retorna o texto sem espaços no inicio/fim

def _parse_linha(linha): # Converte em linha
                        # "nome, telefone" em (nome, telefone)
    linha = linha.strip() # Remove quebras de linha/espaçamentos

    if not linha: # Se a linha estiver vazia
        return None # Não há contato valido

    if "," not in linha: # Se não houver vírgula, o formato está incorreto
        return None # Ignorre linhas inválidas

    nome, telefone = linha.split(",", 1) # Divide as duas parts no primeiro comma

    return _normaliza_texto(nome), _normaliza_texto(telefone)
    # Retorna os campos limpos

def _carrega_contatos(): # Lê todos os contatos do arquivo e devolve
                        # Uma lista de tuplas (nome, telefone)
    if not os.path.exists(ARQUIVO): # Se o arquivo ainda nao existe
        return [] # Retorna lista vazia

    with open(ARQUIVO, "r", encoding = "utf-8") as f: # Abre o arquivo por leitura
        linhas = f.readlines() # Le todas as linhas
        
    contatos = [] # Lista que armazenará os contatos válidos

    for linha in linhas: # Percorre cada linha do arquivo
        parsed = _parse_linha(linha) # Tenta interpretar a linha como contato

        if parsed: # Se conseguiu interpretar
            contatos.append(parsed) # Adiciona a lista de contatos


    return contatos # Devolve a lista de contatos

def _salva_contatos(contatos): # Sobreecreve o arquivo com a lista de contatos
    with open(ARQUIVO, "w", encoding = "utf-8") as F: # Abr o arquivo com a lista de contatos
        for nome, telefone in contatos: # Data cada contato na lista
            F.write(f"{nome}, {telefone}\n") # Escreve no formato "nome, telefone"

# -----------------------------
# CRUD: Create, Read, Update, Delete
# -----------------------------

def criar_contato(nome, telefone): # Cria {adiciona} um novo contato
    nome = _normaliza_texto(nome) # Limpa o nome
    telefone = _normaliza_texto(telefone) # Limpa o telefone

    if not nome or not telefone: # Valida campos obrigatórios
        print("Nome e telefone não podem ser vazios")
        return # Interrompe a função

    contatos = _carrega_contatos() # Carrega contatos existentes
    # Verifica duplicidade simples por nome
    # (didation: em produção poderi checar telefone também)
    if any(c[0].lower() == nome.lower() for c in contatos):
        print(f"já exise um contato com o nome '{nome}'")
        print("utilize atualizar_contatos") # Orienta o usuario
        return # Não duplica

    # Acrescenta o novo contato e salva
    contatos.append((nome, telefone)) # Adiciona tupla (nome, telefone) à lista
    _salva_contatos(contatos) # Persiste no arquivo
    print(f"Contatos: '{nome} adicionado com sucesso!'") # Confirmação

def listar_contatos(): # LÊ (exibe) tdos os contatos
    contatos = _carrega_contatos() # Carrega

    if not contatos: # Se não há contatos
        print("Agenda vazia.") # Mensagem amigavel
        return # Sai da função

    for i, (nome, telefone) in enumerate(contatos, start=1):
        # Enumera os contatos a partir de 1
        print(f"{i}, {nome} = {telefone}")
        # Exibe no formato "1, Nome = Telefone"

def atualizar_contato(nome_antigo, novo_nome, novo_telefone): # Atualiza um contato
    nome_antigo = _normaliza_texto(nome_antigo) # Limpa nome antigo
    novo_nome = _normaliza_texto(novo_nome) # Limpa novo nome
    novo_telefone = _normaliza_texto(novo_telefone) # Limpa novo telefone

    if not novo_nome or not novo_telefone: # # Valida campos
        print("Nome e telefone não podem ser vazios") # Mensagem
        return # Sai

    contatos = _carrega_contatos() # Carrega contatos
    atualizado = False # Flag para saber se achou/atualizou

    for idx, (nome, telefone) in enumerate(contatos):
        # ercorre a lista com indice
        if nome.lower() == nome_antigo.lower():
            # Compara ignorando maiusculas/minusculas
            contatos[idx] = (novo_nome, novo_telefone) # Substitui pelos novos valores
            atualizado = True # Marca que atualizaou
            break # Para apos a primeira ocorrência

    if atualizado: # Se atualizou
        _salva_contatos(contatos) # Persiste as mudanças
        print(f"contato '{nome_antigo}' atualizado para '{novo_nome}'.")
        #Confirmação
    else: # Caso não encontre
        print(f"Contato '{nome_antigo}' não encontrado") # Informa

def deletar_contato(nome):
    nome = _normaliza_texto(nome)
    contatos = _carrega_contatos() # Carrega contatos
    tamanho_antes = len(contatos) # Guarda tamanho original
    # <Mantém apenas os contato cujo nomeNÃO é o informado (ignora maiusculas)
    contatos = [(n, t) for (n, t) in contatos if n.lower() != nome.lower()]
    # Filtra a lista
    if (len(contatos) < tamanho_antes): # Se a lista diminuiu, alguém foi removido
        _salva_contatos(contatos) # Persiste
        print(f"Contato: {nome} removido com sucesso")
    else: # Caso contrário
        print(f"contato '{nome}' não encontrado.") # Informa

# -----------------------------
# Menu de interações
# -----------------------------

def menu(): # Função principal do menu interativo
    while True:
        print("\n-- Agenda Telefônica --") # Titulo do menu
        print("1, Criar contato") # Opção 1
        print("2, Listar contatos") # Opção 2
        print("3, Atualizar Contato") # Opção 3
        print("4, Deletar contato") # Opção 4
        print("5, Sair") # Opção 5

        opcao = input("Escolha: ").strip() # Lê a opção do usuario e remove espaços

        if opcao == "1": # Se escolher criar
            nome = input("Nome: ") # Solicita nome
            telefone = input("telefone: ") # Solicita telefone
            criar_contato(nome, telefone) # Chama a função de criação

        elif opcao == "2": # Seleciona listar
            listar_contatos() # lista todos

        elif opcao == "3":
            antigo = input("Nome do contato a atualizar: ") # Pega o nome atual
            novo = input("Novo nome: ") # Pede o novo nome
            tel = input("Novo telefone: ") # pede o novo telefone
            atualizar_contato(antigo, novo, tel)

        elif opcao == "4": # Se escolher deletar
            nome = input("Nome do contato a deletar: ") # Pede o nome a excluir
            deletar_contato(nome) # Deleta

        elif opcao == "5": # Se escolher sair
            print("Saindo...") # Mensagem de saída
            break # Interrompe o loop e encerra o programa

        else: # Qualquer outra entrada
            print("Opção inválida: Tente novamente.") # Alerta de opção inválida

# Chama o menu apenas se o arquivo for executado diretamente (boa prática)
if __name__ == "__main__": # Bloco de proteção do script
    menu() # Inicia o menu interativo
