# Exercício 76 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência. No final, mostre uma listagem de preços, organizando os dados em forma tabular.

# -------------------------------------------------------------------------------------------------------

# LÓGICA 

# --- Inicialização de Variáveis ------------------------------------------------------------------------

tupla_produto = ('Sabão de Coco', 15.7, 'Amaciante', 20.5, 'Água Sanitária', 7.9, 'Bucha', 5.8)

# -------------------------------------------------------------------------------------------------------

# --- Loop de Exibição de Tabela ------------------------------------------------------------------------

# o loop pula o indice de 2 em 2 dentro da tupla paara pegar as fatias de par 'chave-valor'

print('   produto  |  preço  ')
for i in range (2, len(tupla_produto)+1, 2):
    print(tupla_produto[(i-2):i])

# -------------------------------------------------------------------------------------------------------



