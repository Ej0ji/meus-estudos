'''
Algoritmo de Geração de Matriz Dimensionável
'''

print(f'{' Listas Compostas para Gerar Matriz Dimensionável ':=^58}\n')

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lado_matriz = int(input('Digite qual será o tamanho da Matriz a partir do tamanho de seu lado: '))
matriz = list()
i_linha = int()

# -------------------------------------------------------------------------------------------------------

# Adiciona listas vazias dentro da lista 'Matriz' para representar os espaços das linhas
for i in range(lado_matriz):
    matriz.append(list())

# Itera dentro de cada uma das listas vazias ("linhas") adicionadas anteriormente para que sejam inseridos os valores das "colunas"
for linha in matriz:

    i_linha += 1
    valor = str()

    for i_coluna in range(lado_matriz):

       # valor = input(f'Digite o valor da coordenada {i_linha, i_coluna}: ') # Se quiser inserir manualmente cada valor dentro da matriz ;)
        valor += 1
        linha.append(valor)

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Resultados ----------------------------------------------------------------------------

print(f'Matriz {lado_matriz}x{lado_matriz}:\n')

for linha in matriz:
    for item in linha:
        print(f'[{item: ^1}]', end='')
    print()
    
print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------