# Exercício 68 - Aula 15
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Fazer um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

# IMPORTAÇÕES

from random import randint
from random import choice

# LÓGICA

# --- Inicialização de Variáveis Globais -------------------------------------

vencedor = ''
perdedor = ''

escolha_sorte = randint(1,2)

tipo_jogada_jogador = ''

# ----------------------------------------------------------------------------

# --- Escolha de Iniciador de Escolha de tipo de Jogada ----------------------

escolha_sorte_jogador = int(input('Digite 1 ou 2. Caso acerte o número você iniciará a jogada!: '))

while escolha_sorte_jogador not in [1,2]: 
    escolha_sorte_jogador = int(input('Digite novamente! Escolha somente 1 ou 2: '))

escolha_sorte_maquina = randint(1,2)

# Loop para garantir que a sorte da máquina e do jogador não empate
while escolha_sorte_jogador == escolha_sorte_maquina:

    escolha_sorte_jogador = int(input('Digite novamente 1 ou 2. A máquina escolheu o mesmo valor sem querer: '))

    while escolha_sorte_jogador not in [1,2]: 
        escolha_sorte_jogador = int(input('Digite novamente! Escolha somente 1 ou 2: '))

    escolha_sorte_maquina = randint(1,2)

if escolha_sorte == escolha_sorte_jogador:

    print('\nParabéns! Você recebeu o direito de escolher o tipo de jogada primeiro!')

    tipo_jogada_jogador = input('Par OU Ímpar?: ').upper()

    while tipo_jogada_jogador.upper() not in ['PAR', 'ÍMPAR']: 
        tipo_jogada_jogador = input('Digite novamente! Escolha somente par ou ímpar: ').upper()

    if tipo_jogada_jogador == 'PAR':
        tipo_jogada_maquina = 'ÍMPAR'
    else:
        tipo_jogada_maquina = 'PAR'

    print(f'Você escolheu {tipo_jogada_jogador}, logo a máquina receberá o tipo de jogada {tipo_jogada_maquina}!\n')

else:

    tipo_jogada_maquina = choice(['PAR', 'ÍMPAR'])

    if tipo_jogada_maquina == 'PAR':
        tipo_jogada_jogador = 'ÍMPAR'
    else:
        tipo_jogada_jogador = 'PAR'

    print(f'\nNão foi dessa vez! A máquina recebeu o direito de escolher o tipo de jogada primeiro. Ela escolheu {tipo_jogada_maquina}, logo você receberá o tipo de jogada {tipo_jogada_jogador}!\n')

# ----------------------------------------------------------------------------

# --- Escolha de Número de Jogada --------------------------------------------

jogada_maquina = randint(1, 100)

jogada_jogador = int(input('Qual será o número da sua jogada?: '))

numero_jogada_total = jogada_maquina + jogada_jogador
tipo_n_jogada_total = ''

# ----------------------------------------------------------------------------

# --- Escolha do Vencedor e Perdedor -----------------------------------------

if tipo_jogada_maquina == 'PAR' and numero_jogada_total % 2 == 0:

    vencedor = 'Máquina'
    perdedor = 'Jogador'
    tipo_n_jogada_total = 'PAR'

elif tipo_jogada_jogador == 'PAR' and numero_jogada_total % 2 == 0:

    vencedor = 'Jogador'
    perdedor = 'Máquina'
    tipo_n_jogada_total = 'PAR'

if tipo_jogada_maquina == 'ÍMPAR' and numero_jogada_total % 2 != 0:

    vencedor = 'Máquina'
    perdedor = 'Jogador'
    tipo_n_jogada_total = 'ÍMPAR'

elif tipo_jogada_jogador == 'ÍMPAR' and numero_jogada_total % 2 != 0:

    vencedor = 'Jogador'
    perdedor = 'Máquina'
    tipo_n_jogada_total = 'ÍMPAR'

# ----------------------------------------------------------------------------

# --- Exibição de Resultados -------------------------------------------------

print('-' * 40)
print(f'\nA máquina escolheu a jogada do tipo {tipo_jogada_maquina} e o jogador, {tipo_jogada_jogador}.')
print(f'A jogada da máquina foi o número {jogada_maquina} e do jogador foi {jogada_jogador}.\n')
print(f'A soma entre ambos os números resulta no número {numero_jogada_total}, que é {tipo_n_jogada_total}')
print(f'Logo, o(a) vencedor(a) foi o(a) {vencedor}!\n')
print('-' * 40)

# ----------------------------------------------------------------------------