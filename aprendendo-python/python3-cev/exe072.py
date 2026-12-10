# Exercício 72 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha

# Criar um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.

# LÓGICA

# --- Inicialização e Input de Dados ---------------------------------------------------------------

tupla_0_ate_20 = (
    'zero',
    'um',
    'dois',
    'três',
    'quatro',
    'cinco',
    'seis',
    'sete',
    'oito',
    'nove',
    'dez',
    'onze',
    'doze',
    'treze',
    'quatorze',
    'quinze',
    'dezesseis',
    'dezessete',
    'dezoito',
    'dezenove',
    'vinte'
)

print('=============== Apresentando Números Por Extenso ===================\n')

numero_usuario = int(input('Escolha um número inteiro de 0 a 20: '))
while numero_usuario not in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20):
    numero_usuario = int(input('Digite novamente. Escolha um número inteiro de 0 a 20: '))

# --------------------------------------------------------------------------------------------------

# --- Exibição de Resultados -----------------------------------------------------------------------

print('\n====================================================================\n')

print(f'Você escolheu o número {numero_usuario} ({tupla_0_ate_20[numero_usuario]})')

print('\n====================================================================')

# --------------------------------------------------------------------------------------------------