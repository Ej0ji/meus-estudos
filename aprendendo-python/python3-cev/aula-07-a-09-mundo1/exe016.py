# Exercício 16 - Aula 8
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia um número real qualquer inserido via teclado (ex: 6.127) e exiba na tela apenas a sua porção inteira (ex: 6). Dica: Explore as funções do módulo math.

# -----------------------------------------------------------------------------

# --- IMPORTAÇÕES -------------------------------------------------------------

from math import trunc

# --- Inicialização, Conversão e Input de Dados -------------------------------

print("-" * 55)

num_real = float(input("Digite um número qualquer do conjunto dos Reais: "))

num_real_truncado = trunc(num_real)

print("-" * 55)

# --- Exibição de Dados -------------------------------------------------------

print("A porção inteira de {}, é {}.".format(num_real, num_real_truncado))

print("-" * 55)

# -----------------------------------------------------------------------------