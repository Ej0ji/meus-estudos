# Exercício 22 - Aula 9
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia um número de 0 a 9999 e exiba na tela cada um dos dígitos separados por
# unidade, dezena, centena e milhar, utilizando lógica de string ou matemática.

# OPÇÃO 1 - LÓGICA DE STRINGS -------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 70)

numero = input("Digite um número de 0 a 9999 no formato xxxx (ex: 0012 e 2134): ").strip()

print("-" * 70)

# --- Lógica de Transformação e Exibição de Dados -----------------------------

print("As casas decimais do número {} são:".format(numero))

print("UNIDADES: {}".format(numero[len(numero) - 1]))
print("DEZENAS: {}".format(numero[len(numero) - 2]))
print("CENTENAS: {}".format(numero[len(numero) - 3]))
print("MILHARES: {}".format(numero[len(numero) - 4]))

print("-" * 70)

# OPÇÃO 2 - LÓGICA MATEMÁTICA -------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 70)

numero = int(input("Digite um número de 0 a 9999: "))

print("-" * 70)

# --- Lógica de Transformação e Exibição de Dados -----------------------------

print("As casas decimais do número {} são:".format(numero))

print("UNIDADES: {}".format(numero // 1 % 10))
print("DEZENAS: {}".format(numero // 10 % 10))
print("CENTENAS: {}".format(numero // 100 % 10))
print("MILHARES: {}".format(numero // 1000 % 10))

print("-" * 70)

# -----------------------------------------------------------------------------