# Exercício 86 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que o usuário declare uma matriz de dimensão 3×3
# e preencha com valores lidos pelo teclado.
# No final, mostre a matriz na tela, com a formatação correta.

# -----------------------------------------------------------------------------

# --- Enunciado ---------------------------------------------------------------

print(f"{" Listas Compostas para Gerar Matriz 3x3 ":=^60}\n")

# --- Inicialização e Input de Dados ------------------------------------------

matriz = [[], [], []]
i_linha = 0

for linha in matriz:

    i_linha += 1

    for i_coluna in range(3):
        valor = input(f"Digite o valor da coordenada {i_linha, i_coluna}: ")
        linha.append(valor)

print(f"\n{"=" * 60}\n")

# --- Exibição de Dados da Matriz ---------------------------------------------

print("Matriz 3x3:\n")

for linha in matriz:
    for item in linha:
        print(f"[{item: ^7}]", end="")
    print()
    
print(f"\n{"=" * 60}\n")

# -----------------------------------------------------------------------------