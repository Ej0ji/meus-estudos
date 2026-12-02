# Exercício 65 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

# LÓGICA

# --- Inicialização e Input de Dados --------------------------------------------------------------------

print('Vamos analisar números inteiros!')
print('--' * 40)

lista_numeros_input = []

numero_input = 0
numero_maior = 0
numero_menor = 0
comando_saida = 'S'

# -------------------------------------------------------------------------------------------------------

# --- Lógica de Loop ------------------------------------------------------------------------------------

while comando_saida.upper() == 'S':
    numero_input = int(input('Digite um número inteiro qualquer para ser armazenado: '))
    comando_saida = input('Deseja inserir mais um número? (S/N): ')
    lista_numeros_input.append(numero_input)

# -------------------------------------------------------------------------------------------------------

# --- Print de Resultados -------------------------------------------------------------------------------

print('--' * 40)
print('A média dos número(s) inteiro(s) inseridos {}.'.format(round(sum(lista_numeros_input)/len(lista_numeros_input)), 2))
print('O maior número inteiro inserido foi: {}.'.format(max(lista_numeros_input)))
print('O menor número inteiro inserido foi: {}.'.format(min(lista_numeros_input)))

# -------------------------------------------------------------------------------------------------------