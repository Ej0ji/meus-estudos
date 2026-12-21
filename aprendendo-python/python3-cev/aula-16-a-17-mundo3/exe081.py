# Exercício 81 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia vários números e os coloque em uma lista.
# Ao final, mostre a quantidade de números digitados, a lista em ordem decrescente
# e indique se o valor 5 foi digitado.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_numeros = list()
input_valor = ''
indice_numero = 0
numero_5_existe = False

# -------------------------------------------------------------------------------------------------------

# --- Loop de Adição de Número a Lista Decrescente ------------------------------------------------------

print(f'{'Lista de Números Ordenada Decrescente':=^60}\n')


while True:

    indice_numero += 1

    input_valor = input(f'Digite o {indice_numero} número: ').strip().upper()
    if input_valor.isnumeric() == True:
        lista_numeros.append(float(input_valor))
    elif input_valor == 'PARAR':
        break
    else:
        while input_valor.isnumeric() == False and input_valor != 'PARAR':
            input_valor = input(f'Valor inválido. Digite o {indice_numero} número novamente: ').strip().upper()
        lista_numeros.append(float(input_valor))


lista_numeros.sort(reverse=True)

if 5 in lista_numeros:
    numero_5_existe = True

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------


print(f'Lista Ordenada de Forma Decrescente: {lista_numeros}')
print(f'Quantidade de Números da Lista: {len(lista_numeros)}')

if numero_5_existe == True:
    print(f'Por fim, o número 5 foi encontrado dentro da lista!')
else:
    print(f'Por fim, o número 5 não foi encontrado dentro da lista!')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------