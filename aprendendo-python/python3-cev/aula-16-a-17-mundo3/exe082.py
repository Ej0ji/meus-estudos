# Exercício 82 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia vários valores e os coloque em uma lista.
# Ao final, separe os números pares e ímpares em listas distintas.
# Mostre a lista original e as duas listas resultantes.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_numeros = list()
lista_n_pares = list()
lista_n_impares = list()
input_valor = ''
indice_numero = 0

# -------------------------------------------------------------------------------------------------------

# --- Loop de Adição de Número a Lista Completa, de Pares e Ímpares -------------------------------------

print(f'{'Lista de Números Pares e Ímpares':=^60}\n')


while True:

    indice_numero += 1

    input_valor = input(f'Digite o {indice_numero} número: ').strip().upper()

    if input_valor.isnumeric() == True:
        lista_numeros.append(float(input_valor))
        if float(input_valor) % 2 == 0:
            lista_n_pares.append(float(input_valor))
        else:
            lista_n_impares.append(float(input_valor))
    elif input_valor == 'PARAR':
        break
    else:
        while input_valor.isnumeric() == False and input_valor != 'PARAR':
            input_valor = input(f'Valor inválido. Digite o {indice_numero} número novamente: ').strip().upper()
        lista_numeros.append(float(input_valor))
        if float(input_valor) % 2 == 0:
            lista_n_pares.append(float(input_valor))
        else:
            lista_n_impares.append(float(input_valor))

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'Lista de Números Completa: {lista_numeros}')
print(f'Lista de Números Pares: {lista_n_pares}')
print(f'Lista de Números Ímpares: {lista_n_impares}')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------