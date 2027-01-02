# Exercício 60 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Fazer um programa que leia um número qualquer e mostre o seu fatorial.

# -----------------------------------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 50)
numero_n = int(input("Digite um número qualquer para calcular o Fatorial dele: "))
print("-" * 50)

flag_primeira_iteracao = numero_n
produto = 0
primeiro_n = 0

# --- Lógica Regressiva de Fatorial -------------------------------------------

while numero_n > 1:
    if flag_primeira_iteracao == numero_n:
        primeiro_n = numero_n
        numero_n -= 1
        produto = primeiro_n * numero_n
    else:
        numero_n -= 1
        produto = produto * numero_n

# --- Saída do Resultado Fatorial ---------------------------------------------

print("O produto fatorial de {} é {}.".format(primeiro_n, produto))

print("-" * 50)

# -----------------------------------------------------------------------------