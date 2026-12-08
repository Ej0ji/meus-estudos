# Exercício 71 - Aula 15
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues. OBS: considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.

# LÓGICA 1 (while loop)

# --- Inicialização e Input de Dados Globais --------------------------------

print('==================== CAIXA ELETRÔNICO =======================\n')

# vas = Valor a Sacar
vas = int(input('Digite o valor que deseja sacar: R$ '))
print('\n=============================================================')

vas_de_exibicao = vas
qtd_notas_50 = 0
qtd_notas_20 = 0
qtd_notas_10 = 0
qtd_notas_1 = 0

# ---------------------------------------------------------------------------

# --- Loop de Contagem de Cédulas -------------------------------------------

while vas >= 50:
    vas -= 50
    qtd_notas_50 += 1
while vas >= 20 and vas < 50:
    vas -= 20
    qtd_notas_20 += 1
while vas >= 10 and vas < 20:
    vas -= 10
    qtd_notas_10 += 1        
while vas >= 1 and vas < 10:
    vas -= 1
    qtd_notas_1 += 1

# ---------------------------------------------------------------------------

# --- Exibição de Resultados ------------------------------------------------
        
print(f'\nO valor de R${vas_de_exibicao} será sacado em quantidades de:')
print(f'\n{int(qtd_notas_50)} de R$50 | {int(qtd_notas_20)} de R$20 | {int(qtd_notas_10)} de R$10 | {int(qtd_notas_1)} de R$1\n')
print('=============================================================')

# ---------------------------------------------------------------------------


'''
# LÓGICA 2 (for loop)

# --- Inicialização e Input de Dados Globais --------------------------------

print('==================== CAIXA ELETRÔNICO =======================\n')

# vas = Valor a Sacar
vas = input('Digite o valor que deseja sacar: R$ ')
print('\n=============================================================')

comprimento_vas = len(vas)

qtd_notas_50 = 0
qtd_notas_20 = 0
qtd_notas_10 = 0
qtd_notas_1 = 0

# ---------------------------------------------------------------------------

# --- Loop de Contagem de Cédulas -------------------------------------------

for i in range(comprimento_vas):
    decomposicao_vas = int(vas[i]) * 10 ** (comprimento_vas - (i+1))

    if (decomposicao_vas % 50) == 0:
        qtd_notas_50 += decomposicao_vas / 50
    elif (decomposicao_vas % 20) == 0:
        qtd_notas_20 += decomposicao_vas / 20
    elif (decomposicao_vas % 20) != 0 and decomposicao_vas / 20 >= 1:
        qtd_notas_20 += int(decomposicao_vas / 20)
        qtd_notas_10 += ((decomposicao_vas / 20) - qtd_notas_20) * 20
    elif (decomposicao_vas % 10) == 0:
        qtd_notas_10 += decomposicao_vas / 10
    elif (decomposicao_vas % 10) != 0 and decomposicao_vas / 10 >= 1:
        qtd_notas_10 += int(decomposicao_vas / 10)
        qtd_notas_1 += ((decomposicao_vas / 10) - qtd_notas_10) * 10
    else:
        qtd_notas_1 += decomposicao_vas

# ---------------------------------------------------------------------------

# --- Exibição de Resultados ------------------------------------------------
        
print(f'\nO valor de R${vas} será sacado em quantidades de:')
print(f'\n{int(qtd_notas_50)} de R$50 | {int(qtd_notas_20)} de R$20 | {int(qtd_notas_10)} de R$10 | {int(qtd_notas_1)} de R$1\n')
print('=============================================================')

# ---------------------------------------------------------------------------
'''