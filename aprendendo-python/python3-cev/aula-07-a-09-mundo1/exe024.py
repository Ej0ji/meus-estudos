# Exercício 24 - Aula 9
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia o nome de uma pessoa e identifique se ela possui "Silva" em qualquer parte do nome.

# -----------------------------------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 35)

nome_pessoa = input("Digite um nome de uma pessoa: ").strip()

print("-" * 35)

# --- Lógica de Transformação e Exibição de Dados -----------------------------

nome_pessoa_transformada = nome_pessoa.title()

nome_contem_silva = "Silva" in nome_pessoa_transformada

print(nome_contem_silva)

print("-" * 35)

# -----------------------------------------------------------------------------

