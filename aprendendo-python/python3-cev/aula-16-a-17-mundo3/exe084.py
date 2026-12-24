# Exercício 84 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Fazer um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre:

# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

print(f'{'Analisador de Pesos de Pessoas':=^60}\n')

lista_pessoas = list()
lista_top_pesados = list()
lista_top_leves = list()
maior_peso = int()
menor_peso = int()
pessoa = list()
parar_insercao_pessoa = 'S'

# -------------------------------------------------------------------------------------------------------

# --- Loop de Classificação de Pessoas Cadastradas ------------------------------------------------------

while parar_insercao_pessoa != 'N':

    pessoa.append(str(input('Digite o nome de uma pessoa: ')).strip().capitalize())
    pessoa.append(int(input('Digite o peso dessa pessoa: ')))
    lista_pessoas.append(pessoa[:])

    pessoa.clear()

    parar_insercao_pessoa = input('Deseja prosseguir? (S/N): ').strip().upper()

    while parar_insercao_pessoa != 'N' and parar_insercao_pessoa != 'S':
        parar_insercao_pessoa = input('Digite um valor válido. Deseja prosseguir? (S/N): ').strip().upper()

for peso_pessoa in lista_pessoas:
    if peso_pessoa[1] >= maior_peso:
        maior_peso = peso_pessoa[1]
    elif menor_peso == 0:
        menor_peso = peso_pessoa[1]
    elif peso_pessoa[1] <= menor_peso:
        menor_peso = peso_pessoa[1]

for pessoa in lista_pessoas:
    if pessoa[1] == maior_peso:
        lista_top_pesados.append(pessoa[0])
    elif pessoa[1] == menor_peso:
        lista_top_leves.append(pessoa[0])

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'\n{'=' * 60}\n')

print(f'Total de Pessoas Cadastradas: {len(lista_pessoas)}')

if menor_peso == 0:
    print(f'Só há pessoas com o mesmo peso de {maior_peso} kg: {lista_top_pesados}')
else:
    print(f'As pessoas mais pesadas cadastradas têm {maior_peso} kg, essas são: {lista_top_pesados}')
    print(f'As pessoas mais leves cadastradas têm {menor_peso} kg, essas são: {lista_top_leves}')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------
