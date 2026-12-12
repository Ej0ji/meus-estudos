# Exercício 70 - Aula 15
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:

# A) qual é o total gasto na compra.

# B) quantos produtos custam mais de R$1000.

# C) qual é o nome do produto mais barato.

# LÓGICA

# --- Inicialização de Variáveis Globais -----------------------------------------------

opcao_acao = 'S'
qtd_iteracao = 0
valor_total_compra = 0
qtd_produto_maior_1000_reais = 0
nome_produto_mais_barato = ''
valor_produto_mais_barato = 0

# -------------------------------------------------------------------------------------

# --- Loop de Input e Análise de dados ------------------------------------------------

print('================= ANÁLISE DE DADOS DE COMPRAS =====================')

while opcao_acao == 'S':

    qtd_iteracao += 1

    print('--' * 33)
    nome_produto = input('Digite o nome do produto: ').strip().upper()
    preco_produto = float(input('Digite o valor do produto: R$'))

    valor_total_compra += preco_produto

    if preco_produto > 1000:
        qtd_produto_maior_1000_reais += 1

    if qtd_iteracao == 1:

        nome_produto_mais_barato = nome_produto
        valor_produto_mais_barato = preco_produto

    elif preco_produto < valor_produto_mais_barato:

        nome_produto_mais_barato = nome_produto
        valor_produto_mais_barato = preco_produto

    print('--' * 33)
    opcao_acao = input('Deseja continuar inserindo produtos? (S/N): ').strip().upper()
    while opcao_acao not in ['S', 'N']:
        opcao_acao = input('Digite S ou N. Deseja continuar?: ').strip().upper()

# -------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------

print('--' * 33)
print(f'O valor total das compras foi: {valor_total_compra}.')
print(f'A quantidade de produtos com o valor maior que R$1000 foi: {qtd_produto_maior_1000_reais}.')
print(f'O produto mais barato inserido foi: {nome_produto_mais_barato} por R${valor_produto_mais_barato}.')
print('--' * 33)

# -------------------------------------------------------------------------------------