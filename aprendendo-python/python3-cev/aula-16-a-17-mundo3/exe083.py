# Exercício 83 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa onde o usuário digite uma expressão qualquer que use parênteses.
# Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

# --- Inicialização de Variáveis ------------------------------------------------------------------------

print(f'{'Validador de Expressão':=^60}\n')

expressao = input('Digite uma expressão matemática que contenha no máximo parênteses: ')
lista_validadora_express = list()
e_express_invalida = False
iteracao = 0

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Loop Gerador de Validação de Expressão ------------------------------------------------------------

for caractere in expressao:

    iteracao += 1

    if caractere == '(':
        lista_validadora_express.append(caractere)

    elif caractere == ')' and iteracao == 1:
        e_express_invalida = True
        break

    elif caractere == ')':
        if '(' in lista_validadora_express:
            ult_parentese_aberto = lista_validadora_express.index('(')
            lista_validadora_express.pop(ult_parentese_aberto)
        else:
            e_express_invalida = True
            break

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

if lista_validadora_express == [] and e_express_invalida == False:
    print(f'A expressão {expressao} é matemáticamente válida.')
else:
    print(f'A expressão {expressao} é matemáticamente inválida.')

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------