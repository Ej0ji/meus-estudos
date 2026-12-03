# # Exercício 67 - Aula 15
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Fazer um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.

# LÓGICA

# --- Inicialização de Variáveis Globais --------------------------------------------

numero_input = 0

# -----------------------------------------------------------------------------------

# --- Lógica de Loop de Tabuada -----------------------------------------------------

while numero_input >= 0:

    numero_input = int(input('Digite um número inteiro para calcular sua tabuada. (Números negativos encerram o programa): '))

    print(f'Tabuada de {numero_input}:')
    print('-' * 20)

    for i in range (1, 13):
        print(f'{i} X {numero_input} = {i * numero_input}')

    print('-' * 20)

# -----------------------------------------------------------------------------------