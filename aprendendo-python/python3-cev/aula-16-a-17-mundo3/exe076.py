# Exercício 76 - Aula 16
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços,
# na sequência. No final, mostre uma listagem de preços, organizando os dados em forma tabular.

# -----------------------------------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

tupla_produto = ("Sabão de Coco", 15.7, "Amaciante", 20.5, "Água Sanitária", 7.9, "Bucha", 5.8, "Máquina de Lavar", 2580.90)

# --- Loop de Lógica e Exibição de Tabela de Produto/Preço --------------------

# O loop pula o indice de 2 em 2 dentro da tupla paara pegar as fatias de par "chave-valor"

print(f"{"Tabela de Produtos":=^40}")
print("=" * 40)
print(f"|{"produto": ^22}", end="")
print(f"|{"preço": ^15}|")
print("=" * 40)

for i in range (len(tupla_produto)):
    
    if i % 2 == 0:
        # Todo índice par é um nome de produto. O valor é apresentado centralizado ocupando 19 caracteres 
        print(f"|{tupla_produto[i]: ^22}|", end="") 
    else:
        # Todo índice ímpar é um valor de produto. O valor é apresentado a esquerda com 2 casas decimais em R$
        print(f"R$ {tupla_produto[i]: >12.2f}|") 

print("=" * 40)

# -----------------------------------------------------------------------------



