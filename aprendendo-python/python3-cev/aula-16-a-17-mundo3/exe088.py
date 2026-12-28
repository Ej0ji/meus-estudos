# Exercício 88 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Fazer um programa que ajude um jogador da MEGA SENA a criar palpites.
# O programa vai perguntar quantos jogos serão gerados
# e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

# -------------------------------------------------------------------------------------------------------

# IMPORTAÇÕES

# -------------------------------------------------------------------------------------------------------

from random import randint as rdint

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

print(f'{' Opções de Jogos da Mega Sena ':=^58}\n')

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_jogos = list()
qtd_jogos = int(input('Quantos jogos deseja jogar?: '))

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Loop de Geração de Jogos da Mega Sena -------------------------------------------------------------

for i in range(qtd_jogos):

    jogo = list()

    while len(jogo) < 6:
        opcao_numero = rdint(1, 60)
        if opcao_numero not in jogo:
            jogo.append(opcao_numero)
        else:
            continue

    jogo.sort()
    lista_jogos.append(jogo[:])


# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'A lista de {qtd_jogos} opções de jogos possui os seguintes números:\n')

for indice, jogo in enumerate(lista_jogos, start=1):

    print(f'{indice}o jogo: {jogo}')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------
