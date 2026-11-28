# Exercício 61 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Refazer o exercício 51 -> ler o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da progressão usando a estrutura while.

# LÓGICA

# -- Inicialização e Input de Dados -------------------------------------------------

a = float(input('Insira o valor do primeiro termo (algum número racional) da P.A.: '))

r = float(input('Agora, o valor da razão (algum número racional) desta P.A.: '))

lista_pa = [a]

# -----------------------------------------------------------------------------------

# --- Lógica da PA ------------------------------------------------------------------

while len(lista_pa) < 10:
    a += r
    lista_pa.append(a)

# -----------------------------------------------------------------------------------

# --- Exibição da PA ----------------------------------------------------------------

print('PA do valor {} com r = {}: {}'.format(a, r, lista_pa))

# -----------------------------------------------------------------------------------