# Exercício 73 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:

# a) Os 5 primeiros times.

# b) Os últimos 4 colocados.

# c) Times em ordem alfabética.

# d) Em que posição está o time da Chapecoense.

# -----------------------------------------------------------------------------------------------------------

# LÓGICA

# --- Inicialização da Tupla --------------------------------------------------------------------------------

podio_campeonato = (
    'Botafogo',
    'Palmeiras',
    'Flamengo',
    'Fortaleza',
    'Internacional',
    'São Paulo',
    'Corinthians',
    'Bahia',
    'Cruzeiro',
    'Atlético Mineiro',
    'Vasco da Gama',
    'Chapecoense',
    'Criciúma',
    'Juventude',
    'Atlético Paranaense',
    'Grêmio',
    'Fluminense',
    'Cuiabá',
    'Atlético Goianiense',
    'Coritiba'
)

# -----------------------------------------------------------------------------------------------------------

# --- Os 5 Primeiros Times ----------------------------------------------------------------------------------

print('==' * 30)

print('O ranking dos times nas primeiras colocações é:')

for time_posicao in range(0, 4):

    indice_cresc_ranking = podio_campeonato.index(podio_campeonato[time_posicao])+1

    print(f'{indice_cresc_ranking}o - {podio_campeonato[time_posicao]}')

# ------------------------------------------------------------------------------------------------------------

# --- Os Últimos 4 Colocados ---------------------------------------------------------------------------------

print('==' * 30)

print('O ranking dos times nas últimas colocações é:')
for time_posicao in range(0, 4):

    ultimas_posicoes = ((time_posicao + 1) * (-1)) # Indice de TUPLA das posições de times no ranking, porém invertido

    indice_desc_ranking = podio_campeonato.index(podio_campeonato[ultimas_posicoes])+1 # Indice de posições de times no ranking, porém invertido

    print(f'{indice_desc_ranking}o - {podio_campeonato[ultimas_posicoes]}')

# ------------------------------------------------------------------------------------------------------------

# --- Times Em Ordem Alfabética ------------------------------------------------------------------------------

print('==' * 30)
print(f'A ordem alfabética dos times é: \n{sorted(podio_campeonato)}')

# ------------------------------------------------------------------------------------------------------------

# --- Em Que Posição Está o Time da Chapecoense ---------------------------------------------------------------

print('==' * 30)

indice_posicao_chapecoense = podio_campeonato.index('Chapecoense')
print(f'O time {podio_campeonato[indice_posicao_chapecoense]} está na {indice_posicao_chapecoense}a posição no ranking.')

print('==' * 30)

# ------------------------------------------------------------------------------------------------------------