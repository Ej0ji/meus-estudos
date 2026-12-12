# Exercício 74 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

# -------------------------------------------------------------------------

# IMPORTAÇÕES

from random import randint

# -------------------------------------------------------------------------

# LÓGICA

# --- Inicialização de Variável -------------------------------------------
 
tupla_numero_rand = (randint(0,10), randint(0,10), randint(0,10), randint(0,10), randint(0,10))
maior_valor_tupla = 0
menor_valor_tupla = 0

# -------------------------------------------------------------------------

# --- Lógica de Verificação de Valores ------------------------------------

for i in range(len(tupla_numero_rand)):
    if i == 0:
        maior_valor_tupla = tupla_numero_rand[i]
        menor_valor_tupla = tupla_numero_rand[i]
    elif maior_valor_tupla >= tupla_numero_rand[i]:
        maior_valor_tupla = tupla_numero_rand[i]
    elif menor_valor_tupla <= tupla_numero_rand[i]:
        menor_valor_tupla = tupla_numero_rand[i]

# -------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------

print(f'Tupla de 5 números inteiros aleatórios: {tupla_numero_rand}.\nO menor valor é: {menor_valor_tupla}.\nO maior valor é: {maior_valor_tupla}.')

# -------------------------------------------------------------------------