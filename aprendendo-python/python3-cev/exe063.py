# Exercício 63 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Escrever um programa que leia um número N inteiro qualquer e mostre na tela os N primeiros elementos de uma Sequência de Fibonacci.

# LÓGICA

# --- Inicialização e Input de Dados ------------------------------------------------------

qtd_n_elementos_fib = int(input('Digite um número inteiro qualquer: '))

print('\nEssa será a quantidade de elementos a serem exibidos da sequência de Fibonacci!')
print('--' * 40)

lista_fib = []

i = 0

# -----------------------------------------------------------------------------------------

# --- Lógica e exibição de sequência Fibonacci --------------------------------------------

while qtd_n_elementos_fib > 0:
    # Para gerar a sequência de Fibonacci ocorre a seguinte lógica:
    i += 1
    # iteração 1: lista recebe primeiro elemento Fibonacci = 0
    if i == 1:
        lista_fib.append(0)
    # iteração 2: lista recebe primeiro elemento Fibonacci = 0
    elif i == 2:
        lista_fib.append(1)
    # iteração 3 em diante: lista recebe o terceiro elemento Fibonacci = soma do elemento do penúltimo indice com o do antepenúltimo indice em relação ao indice atual.
    else:
        index_1 = (i-2)
        index_2 = (i-3)
        novo_elemento = lista_fib[index_1] + lista_fib[(index_2)]
        lista_fib.append(novo_elemento)

    qtd_n_elementos_fib -= 1

print('\n{} ELEMENTO(S): {}\n'.format(i, lista_fib))

# -----------------------------------------------------------------------------------------