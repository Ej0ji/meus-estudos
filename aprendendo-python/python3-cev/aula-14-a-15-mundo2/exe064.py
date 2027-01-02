# Exercício 64 - Aula 14
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia vários números inteiros pelo teclado.
# O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada.
# No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).

# -----------------------------------------------------------------------------

# --- Enunciado ---------------------------------------------------------------

print("-" * 80)
print("Vamos contar e somar números inteiros!")
print("-" * 80)

# --- Inicialização e Input de Dados ------------------------------------------

lista_numeros_input = []

numero_input = 0

# --- Lógica de Loop para Armazenamento de Variável ---------------------------

while numero_input != 999:
    numero_input = int(input("Digite um número inteiro qualquer para ser armazenado. Caso insira 999 o programa será encerrado: "))
    if numero_input != 999:
        lista_numeros_input.append(numero_input)

# --- Exibição de Dados -------------------------------------------------------

print("Foram inseridos {} número(s) inteiro(s).".format(len(lista_numeros_input)))
print("A soma dos valores dos números inteiros inputados foi de: {}.".format(sum(lista_numeros_input)))

print("-" * 80)

# -----------------------------------------------------------------------------