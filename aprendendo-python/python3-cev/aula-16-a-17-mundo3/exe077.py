# Exercício 77 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

# -------------------------------------------------------------------------------------------------------

# LÓGICA 

# --- Inicialização de Variáveis ------------------------------------------------------------------------

tupla_palavras = ('Banana', 'Sol', 'Trilho', 'Caverna', 'Uva', 'Cueca', 'BR')

# -------------------------------------------------------------------------------------------------------

# --- Loop de Exibição de Palavras e Vogais -------------------------------------------------------------

print(f'{'Visualizador de Vogais':=^35}')

for indice_palavra in range(len(tupla_palavras)):
    print(f'{tupla_palavras[indice_palavra]:.<15}', end='')

    print(f'Vogais:', end=' ')

    for i in range(len(tupla_palavras[indice_palavra])):
        if (tupla_palavras[indice_palavra][i]).lower() in 'aeiou':
            print(tupla_palavras[indice_palavra][i], end=' ')

    print()

print('=' * 35)

# -------------------------------------------------------------------------------------------------------