# Exercício 79 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa onde o usuário possa digitar vários valores numéricos.
# Cadastre esses valores em uma lista, sem aceitar valores duplicados.
# Ao final, exiba os valores únicos em ordem crescente.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_numeros = []
input_valor = ''
contador = 0

print(f'{' LISTA DE NÚMEROS CRESCENTE ':=^60}')
print("Digite algum número para adicionar a lista.\nDigite PARAR para interromper o loop:")
print('=' * 60)

# -------------------------------------------------------------------------------------------------------

# --- Loop de Adição de Número a Lista ------------------------------------------------------------------

while True:
    contador += 1
    input_valor = input(f'Digite o {contador} número: ').strip()

    if input_valor.isnumeric() == True and float(input_valor) not in lista_numeros:
        lista_numeros.append(float(input_valor))
    elif input_valor.upper() == 'PARAR':
        break
    else:
        while input_valor.isnumeric() == False or float(input_valor) in lista_numeros:
            input_valor = input(f'Valor inválido ou repetido. Digite o {contador} número novamente: ')

lista_numeros.sort()

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print('=' * 60)
print(f'\nA lista de número em ordem crescente é:\n{lista_numeros}\n')
print('=' * 60)

# -------------------------------------------------------------------------------------------------------