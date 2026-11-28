# Exercício 62 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Melhorar o exercício 61 -> perguntar para o usuário se ele quer mostrar mais alguns termos. O programa encerrará quando ele disser que quer mostrar 0 termos.

# LÓGICA

# -- Inicialização e Input de Dados Global ------------------------------------------

qtd_termos = 1

qtd_termos = int(input('Quantos termos a P.A. deverá exibir? Insira 0 para encerrar o programa: '))

# -----------------------------------------------------------------------------------

# --- Loop principal do programa ----------------------------------------------------

while qtd_termos != 0:

# -- Inicialização e Input de Dados -------------------------------------------------

    a = float(input('\nInsira o valor do primeiro termo (algum número racional) da P.A.: '))

    r = float(input('\nAgora, o valor da razão (algum número racional) desta P.A.: '))

    

    lista_pa = [a]

# -----------------------------------------------------------------------------------

# --- Lógica da PA ------------------------------------------------------------------

    while len(lista_pa) < qtd_termos:
        a += r
        lista_pa.append(a)

# -----------------------------------------------------------------------------------

# --- Exibição da PA ----------------------------------------------------------------

    print('\nPA do valor {} com r = {}: {}\n'.format(a, r, lista_pa))
    qtd_termos = int(input('Deseja ver mais termos de uma nova P.A? Se sim, insira uma nova quantidade de termos, senão insira 0: '))

# -----------------------------------------------------------------------------------

# -----------------------------------------------------------------------------------