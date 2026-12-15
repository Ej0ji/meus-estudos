# Exercício 78 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia 5 valores numéricos inteiros e os guarde em uma lista. No final, mostre o maior e o menor valor digitado e suas posições na lista.

# ----------------------------------------------------------------------------

# LÓGICA

# --- Inicialização e Input de Dados -----------------------------------------

print(f'{'Lista de Números Inteiros':=^40}\n')
lista_numeros = []

for i in range(5):
    lista_numeros.append(int(input(f'{f'Digite o {i + 1} número: ':+>20}')))

print(f'\n{'=' * 40}\n')

# ----------------------------------------------------------------------------

# --- Lógica de Procura dos Maiores e Menores Números da Lista ---------------

n_maior = max(lista_numeros)
indice_n_maior = lista_numeros.index(n_maior)

n_menor = min(lista_numeros)
indice_n_menor = lista_numeros.index(n_menor)

# ----------------------------------------------------------------------------

# --- Exibição de Resultados -------------------------------------------------

print(f'Lista de números inteiros: {lista_numeros}')
print(f'Maior número (primeira ocorrência): Valor: {n_maior} - Índice: {indice_n_maior}')
print(f'Menor número (primeira ocorrência): Valor: {n_menor} - Índice: {indice_n_menor}')
print(f'\n{'=' * 40}\n')

# ----------------------------------------------------------------------------