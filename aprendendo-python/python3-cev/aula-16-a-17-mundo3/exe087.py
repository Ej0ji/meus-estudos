# Exercício 87 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Aprimore o exercício 86, mostrando no final:
# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.

# -----------------------------------------------------------------------------

# --- Enunciado ---------------------------------------------------------------

print(f"{" Listas Compostas para Gerar Matriz 3x3 v2 ":=^60}\n")

# --- Inicialização e Input de Dados e Cálculos da Matriz --------------------- 

matriz = [[], [], []]
i_linha = 0
total_valores_pares = 0
total_valores_col3 = 0
maior_valor_linha2 = 0

for linha in matriz:

    for i_coluna in range(3):

        valor = int(input(f"Digite o valor da coordenada {i_linha, i_coluna}: "))

        if valor % 2 == 0:
            total_valores_pares += valor
        elif i_coluna == 2:
            total_valores_col3 += valor
        elif i_linha == 1:
            if valor >= maior_valor_linha2:
                maior_valor_linha2 = valor

        linha.append(valor)

    i_linha += 1

print(f"\n{"=" * 60}\n")

# --- Exibição de Resultados --------------------------------------------------

print("Matriz 3x3:\n")

for linha in matriz:
    for item in linha:
        print(f"[{item: ^7}]", end="")
    print("\n")

print(f"""Total de Pares na Matriz: {total_valores_pares}.\n
Total de Valores da Terceira Coluna: {total_valores_col3}.\n
Maior Valor da Segunda Linha: {maior_valor_linha2}.""")

print(f"\n{"=" * 60}\n")

# -----------------------------------------------------------------------------