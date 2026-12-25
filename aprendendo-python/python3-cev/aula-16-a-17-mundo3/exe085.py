# Exercício 85 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa onde o usuário possa digitar sete valores numéricos.
# E cadastre-os em uma lista única que mantenha separados os valores pares e ímpares.
# No final, mostre os valores pares e ímpares em ordem crescente.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

print(f'{'Lista de Lista de Pares e Ímpares':=^60}\n')

lista_numeros = [list(), list()]

# -------------------------------------------------------------------------------------------------------

# --- Loop de Inserção de Dados Pares e Ímpares em Lista ------------------------------------------------

for i in range(7):

    valor = input(f'Digite o {i+1}o valor numerico: ')
    while valor.isnumeric() == False:
        valor = input(f'Digite novamente o {i+1}o valor. O valor deve ser numérico: ')

    valor_numerico = float(valor)

    if valor_numerico % 2 == 0:
        lista_numeros[0].append(valor_numerico)
    else:
        lista_numeros[1].append(valor_numerico)

print(f'\n{'=' * 80}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'A lista completa dos números inseridos (Pares e Ímpares): {lista_numeros}')
print(f'A lista de Pares ordenados: {sorted(lista_numeros[0])}')
print(f'A lista de Ímpares também ordenados: {sorted(lista_numeros[1])}')

print(f'\n{'=' * 80}\n')

# -------------------------------------------------------------------------------------------------------
