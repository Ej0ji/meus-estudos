# Exercício 80 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa onde o usuário digite cinco valores numéricos.
# Cadastre-os diretamente em uma lista já na posição correta, sem usar sort().
# No final, mostre a lista ordenada na tela.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_numeros = list()

# -------------------------------------------------------------------------------------------------------

# --- Loop de Adição de Número a Lista ------------------------------------------------------------------

print(f'{'Lista de Números Ordenada':=^60}\n')

for i in range(5):

    numero = float(input(f'Digite o {i+1} número: '))

    if lista_numeros == []:
        lista_numeros.append(numero)

    elif numero <= lista_numeros[0]:
        lista_numeros.insert(0, numero)

    elif numero >= lista_numeros[-1]:
        lista_numeros.append(numero)

    else:
        indice_desc = 0
        while True:
            indice_desc += -1
            if numero >= lista_numeros[indice_desc]:
                lista_numeros.insert(indice_desc+1, numero)
                break

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'Lista Ordenada de Forma Crescente: {lista_numeros}')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------