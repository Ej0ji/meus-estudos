# Exercício 17 - Aula 8
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Desenvolver um programa que receba o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo.
# O script deve calcular e exibir o comprimento exato da hipotenusa. Dica: Há uma fórmula matemática tradicional (a² + b² = c²),
# mas também existe uma função específica dentro do módulo math que resolve isso instantaneamente.

# RESOLUÇÃO 1 - Sem módulos ---------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 130)

print("Insira os valores a seguir.")

print("-" * 130)

cat_oposto = float(input("Insira o valor do cateto oposto do triângulo: "))
cat_adjacente = float(input("Insira o valor do cateto adjacente do triângulo: "))

# --- Lógica de Cálculo e Exibição de Dados -----------------------------------

print("O valor da hipotenusa do triângulo cujo comprimento do cateto oposto é {} e do cateto adjacente {}, é igual a {}".format(cat_oposto, cat_adjacente, (cat_oposto ** 2 + cat_adjacente ** 2) ** 0.5))

print("-" * 130)

# RESOLUÇÃO 2 - Com módulos ---------------------------------------------------

# --- IMPORTAÇÕES -------------------------------------------------------------

from math import hypot

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 130)

print("Insira os valores a seguir.")

print("-" * 130)

cat_oposto = float(input("Insira o valor do cateto oposto do triângulo: "))
cat_adjacente = float(input("Insira o valor do cateto adjacente do triângulo: "))

# --- Lógica de Cálculo e Exibição de Dados -----------------------------------

print("O valor da hipotenusa do triângulo cujo comprimento do cateto oposto é {} e do cateto adjacente {}, é igual a {}".format(cat_oposto, cat_adjacente, hypot(cat_oposto, cat_adjacente)))

print("-" * 130)

# -----------------------------------------------------------------------------