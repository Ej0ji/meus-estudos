# Exercício 75 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Desenvolver um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:

# A) Quantas vezes apareceu o valor 9.

# B) Em que posição foi digitado o primeiro valor 3.

# C) Quais foram os números pares.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# --- Inicialização e Input de Variáveis ----------------------------------------------------------------

print('============== Análise de Dados de Tupla ==============\n')
n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))
n4 = int(input('Digite o quarto número: '))

tupla_4_numeros = (n1, n2, n3, n4)
print('\n========================================================\n')

# -------------------------------------------------------------------------------------------------------

# --- Análise de Dados ----------------------------------------------------------------------------------

qtd_aparicoes_9 = tupla_4_numeros.count(9)

primeiro_3_tupla = tupla_4_numeros.index(3)

print('Números pares da tupla: ', end='')
for indice_n in range(len(tupla_4_numeros)):
    if tupla_4_numeros[indice_n] % 2 == 0:
        print(f'n{indice_n} = {tupla_4_numeros[indice_n]}', end=' ')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'\nQuantidade de aparições do número 9 na tupla: {qtd_aparicoes_9}\nPosição do primeira aparição do número 3 na tupla: {primeiro_3_tupla}')

print('\n========================================================')

# -------------------------------------------------------------------------------------------------------
