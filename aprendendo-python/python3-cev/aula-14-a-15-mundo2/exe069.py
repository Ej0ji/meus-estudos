# Exercício 69 - Aula 15
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar. No final, mostre:

# A) quantas pessoas tem mais de 18 anos.

# B) quantos homens foram cadastrados.

# C) quantas mulheres tem menos de 20 anos.

# LÓGICA

# --- Inicialização de Variáveis Globais --------------------------------------------------

qtd_pessoas_maior_18 = 0
qtd_homens = 0
qtd_mulheres_maior_20 = 0

opcao_acao = 'S'

# -----------------------------------------------------------------------------------------

# --- Loop de Inserção de Dados de Pessoas + Lógica de Categorização e Contagem -----------

while opcao_acao == 'S':

    print('-' * 40)
    idade_pessoa = int(input('Digite a idade da pessoa: '))

    sexo_pessoa = input('Digite o sexo da pessoa (M/F): ').upper()
    while sexo_pessoa not in ['M', 'F']:
        sexo_pessoa = input('Valor não reconhecido! Digite o sexo da pessoa (M/F): ').upper()

    if idade_pessoa > 18:
        qtd_pessoas_maior_18 += 1

    if sexo_pessoa == 'M':
        qtd_homens += 1

    if sexo_pessoa == 'F' and idade_pessoa > 20: 
        qtd_mulheres_maior_20 += 1

    print('-' * 40)
    opcao_acao = input('Deseja inserir mais alguma pessoa? (S/N): ').upper()
    while opcao_acao not in ['S', 'N']:
        opcao_acao = input('Digite novamente! Deseja inserir mais alguma pessoa? (S/N): ').upper()

# -----------------------------------------------------------------------------------------

# --- Exibição de Resultados --------------------------------------------------------------

print('-' * 40)
print('\nQuantidade total de:')
print(f'Pessoas maiores de 18 anos: {qtd_pessoas_maior_18}.')
print(f'Homens: {qtd_homens}.')
print(f'Mulheres maiores de 20 anos: {qtd_mulheres_maior_20}.\n')
print('-' * 40)

# -----------------------------------------------------------------------------------------