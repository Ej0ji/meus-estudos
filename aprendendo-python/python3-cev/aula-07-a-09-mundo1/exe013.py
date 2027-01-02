# Exercício 13 - Aula 7
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Ler o salário de um funcionário e mostrar seu novo salário com 15% de aumento.

# -----------------------------------------------------------------------------

# --- Inicialização e Input de Dados ------------------------------------------

print("-" * 55)

salario_atual = float(input("Digite o salário do funcionário: R$"))

print("-" * 55)

# --- Lógica de Cálculo de Novo Salário ---------------------------------------

novo_salario = salario_atual * 1.15

# --- Exibição de Dados -------------------------------------------------------

print("O salário do funcionário reajustado em 15% é de R${}".format(round(novo_salario, 2)))

print("-" * 55)

# -----------------------------------------------------------------------------