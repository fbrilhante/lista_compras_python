# -*- coding: utf-8 -*-

# Variáveis globais
proximo_id = 1
lista_de_produtos = []

def exibir_cabecalho():
    print("=======================================")
    print("   Bem-vindo à sua Lista de Compras!   ")
    print("=======================================\n")

def exibir_lista_de_produtos():
    print("--- LISTA DE PRODUTOS ATUAL ---")
    if not lista_de_produtos:
        print("Sua lista de compras está vazia.\n")
    else:
        # Imprime o cabeçalho da tabela
        print(f"{'ID':<5}{'Nome':<20}{'Qtd.':<10}{'Unidade':<12}{'Descrição'}")
        print("-" * 70)
        # Itera sobre cada produto e o exibe de forma formatada
        for produto in lista_de_produtos:
            print(
                f"{produto['id']:<5}"
                f"{produto['nome']:<20}"
                f"{produto['quantidade']:<10}"
                f"{produto['unidade']:<12}"
                f"{produto['descricao']}"
            )
        print("-" * 70)
    print() # Adiciona uma linha em branco para espaçamento


def exibir_menu():
    print("--- MENU DE OPÇÕES ---")
    print("1. Adicionar produto")
    print("2. Remover produto")
    print("3. Pesquisar produtos")
    print("4. Sair do programa")
    # Corrigido: indentação
    escolha = input("Escolha uma opção: ")
    return escolha


def adicionar_produto():
    global proximo_id
    # Variáveis locais
    nome = ""
    unidade_escolha = ""
    unidade = ""
    quantidade_str = ""
    quantidade = 0.0
    descricao = ""
    novo_produto = {}

    print("\n--- Adicionar Novo Produto ---")
    nome = input("Nome do produto: ").strip()

    if nome:
        unidades_validas = {
            '1': 'Quilograma', '2': 'Grama', '3': 'Litro',
            '4': 'Mililitro', '5': 'Unidade', '6': 'Metro', '7': 'Centímetro'
        }
        print("Unidades de Medida:")
        for key, value in unidades_validas.items():
            print(f"  {key}. {value}")

        while unidade_escolha not in unidades_validas:
            unidade_escolha = input("Escolha a unidade de medida (pelo número): ")
            if unidade_escolha not in unidades_validas:
                print("[ERRO] Opção de unidade inválida. Tente novamente.")
        unidade = unidades_validas[unidade_escolha]

        quantidade_valida = False
        while not quantidade_valida:
            try:
                quantidade_str = input(f"Quantidade (em {unidade}): ").replace(',', '.')
                quantidade = float(quantidade_str)
                if quantidade > 0:
                    quantidade_valida = True
                else:
                    print("[ERRO] A quantidade deve ser um número positivo.")
            except ValueError:
                print("[ERRO] Entrada inválida. Por favor, insira um número para a quantidade.")

        descricao = input("Descrição (opcional): ").strip()

        novo_produto = {
            'id': proximo_id,
            'nome': nome,
            'unidade': unidade,
            'quantidade': quantidade,
            'descricao': descricao if descricao else "N/A" 
        }
        lista_de_produtos.append(novo_produto)
        proximo_id += 1

        print(f"\n[SUCESSO] Produto '{nome}' adicionado à lista com o ID {novo_produto['id']}.\n")

    else:
        print("\n[ERRO] O nome do produto não pode ser vazio. Operação cancelada.")

def remover_produto():
    id_para_remover = 0
    produto_encontrado = None
    print("\n--- Remover Produto ---")

    if lista_de_produtos:
        try:
          
            id_para_remover = int(input("Digite o ID do produto que deseja remover: "))

            for produto in lista_de_produtos:
                if produto['id'] == id_para_remover:
                    produto_encontrado = produto
                    break
            
            if produto_encontrado:
                lista_de_produtos.remove(produto_encontrado)
         
                print(f"\n[SUCESSO] Produto '{produto_encontrado['nome']}' (ID: {id_para_remover}) foi removido.\n")
            else:
        
                print(f"\n[ERRO] Produto com ID {id_para_remover} não encontrado.\n")
        
       
        except ValueError:
            print("\n[ERRO] ID inválido. Por favor, insira um número.\n")
    else:
        print("Não há produtos para remover.\n")


def pesquisar_produtos():
    termo_pesquisa = ""
    resultados = []

    print("\n--- Pesquisar Produtos ---")

    if lista_de_produtos:
        termo_pesquisa = input("Digite o nome ou parte do nome do produto para pesquisar: ").strip().lower()

        if termo_pesquisa:
            resultados = [p for p in lista_de_produtos if termo_pesquisa in p['nome'].lower()]
            
            print(f"\n--- Resultados da Pesquisa por '{termo_pesquisa}' ---")
            print(f"Total de produtos encontrados: {len(resultados)}")
            
            if resultados:
                print(f"{'ID':<5}{'Nome':<20}{'Qtd.':<10}{'Unidade':<12}{'Descrição'}")
                print("-" * 70)
                for produto in resultados:
                    print(
                        f"{produto['id']:<5}"
                        f"{produto['nome']:<20}"
                        f"{produto['quantidade']:<10}"
                        f"{produto['unidade']:<12}"
                        f"{produto['descricao']}" 
                    )
                print("-" * 70)
            print()
        else:
 
            print("\n[ERRO] O termo de pesquisa não pode ser vazio.\n")
    else:
        print("Sua lista de compras está vazia. Não há nada para pesquisar.\n")

def main():
    continuar_executando = True
    escolha_usuario = ""
    exibir_cabecalho()
    while continuar_executando:
        exibir_lista_de_produtos()
        escolha_usuario = exibir_menu()
        if escolha_usuario == '1':
            adicionar_produto()
        elif escolha_usuario == '2':
            remover_produto()
        elif escolha_usuario == '3':
            pesquisar_produtos()
        elif escolha_usuario == '4':
            print("\nSaindo da Lista de Compras. Até logo!")
            continuar_executando = False
        else:
            print("\n[ERRO] Opção inválida. Por favor, escolha uma opção de 1 a 4.\n")

if __name__ == "__main__":
    main()



