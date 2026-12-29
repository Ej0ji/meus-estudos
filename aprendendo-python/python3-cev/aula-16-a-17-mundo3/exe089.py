# Exercício 89 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
# No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

print(f'{' Boletim Bimestral ':=^60}\n')

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_dados_alunos = []
contador = 0

# -------------------------------------------------------------------------------------------------------

# --- Loop de Inserção de Dados de Alunos ---------------------------------------------------------------

while True:

    contador += 1
    notas_aluno = []
    dados_aluno = []

    # Local de inserção de nome do aluno. Caso o valor inserido seja numérico (ex: 5.6 ou 5,6) ou vazio
    # O usuário deverá tentar inserir um valor válido novamente, enquanto esse valor não seja nenhum daqueles.
    nome_aluno = input(f'Digite o nome do(a) {contador}º aluno(a): ').strip().capitalize()

    while nome_aluno.replace('.', '', 1).isnumeric() or nome_aluno.replace(',', '', 1).isnumeric() or nome_aluno == '':
        nome_aluno = input(f'Digite um nome válido para o(a) {contador}º aluno(a): ').strip().capitalize()

    for i in range(1, 3):

        nota = input(f'Digite a {i}ª nota do(a) {nome_aluno}: ').strip()

        if ',' in nota:
            nota = nota.replace(',', '.')

        while nota == '' and not nota.replace('.', '', 1).isnumeric():
            nota = input(f'Valor anterior inválido. Digite a {i}ª nota do(a) {nome_aluno} corretamente: ').strip()

        notas_aluno.append(float(nota))

    print(f'\n{'=' * 60}\n')

    dados_aluno.append(nome_aluno)
    dados_aluno.append(notas_aluno)
    lista_dados_alunos.append(dados_aluno[:])

    continuar = input('Deseja inserir dados de mais um aluno? (S/N): ').strip().upper()

    if continuar == 'S':
        print(f'\n{'=' * 60}\n')
        continue
    elif continuar == 'N':
        print(f'\n{'=' * 60}\n')
        break
    else:
        while continuar not in ('S', 'N'):
            continuar = input('Digite S ou N. Deseja inserir dados de mais um aluno? (S/N): ').strip().upper()
            
        print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Boletim -------------------------------------------------------------------------------

print(f'{' Boletim Bimestral Preenchido ':=^60}\n')

print(f'|{'Nº Aluno': ^10}|', end='')
print(f'{'Aluno': ^20}|', end='')
print(f'{'Média': ^10}|')
print('-' * 44)
for i_aluno, dado_aluno in enumerate(lista_dados_alunos, start=1):
    media = round(sum(dado_aluno[1]) / len(dado_aluno[1]), 2)
    print(f'|{f'{i_aluno}º': ^10}|', end='')
    print(f'{dado_aluno[0]: ^20}|', end='')
    print(f'{media: ^10}|')
    print('-' * 44)

print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# --- Exibição de Nota Individual -----------------------------------------------------------------------

while True:

    print('Deseja selecionar alguma nota individual de um aluno?')

    aluno_selecionado = input('Digite o número do aluno ou N para cancelar: ').strip().capitalize()

    while aluno_selecionado != 'N' and not aluno_selecionado.isnumeric():
        aluno_selecionado = input('Digite um número válido de aluno ou N para cancelar: ').strip().capitalize()

    if aluno_selecionado == 'N':
        print('\nBoletim Encerrado!')
        print(f'\n{'=' * 60}\n')
        break
    else:
        aluno_selecionado = int(aluno_selecionado)
        aluno_selecionado -= 1

        print(f'\n|{'Nº Aluno': ^10}|', end='')
        print(f'{'Aluno': ^20}|', end='')
        print(f'{'Nota 1º': ^10}|', end='')
        print(f'{'Nota 2º': ^10}|')
        print('-' * 55)
        print(f'|{f'{i_aluno}º': ^10}|', end='')
        print(f'{dado_aluno[0]: ^20}|', end='')
        print(f'{dado_aluno[1][0]: ^10}|', end='')
        print(f'{dado_aluno[1][1]: ^10}|')
        print('-' * 55)

        print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

# Observação final do exercício: Tentei criar o máximo de contingências para exceptions.
# Mas sem um 'try...except' é impossível conter todos os erros de execução.