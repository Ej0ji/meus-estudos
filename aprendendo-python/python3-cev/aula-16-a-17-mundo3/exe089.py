# Exercício 89 - Aula 17 (parte 2)
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
# No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.

# -------------------------------------------------------------------------------------------------------

# LÓGICA

# -------------------------------------------------------------------------------------------------------

print(f'{' Boletim Bimestral ':=^60}\n')

# --- Inicialização de Variáveis ------------------------------------------------------------------------

lista_dados_alunos = list()
contador = int()

# -------------------------------------------------------------------------------------------------------

# --- Loop de Inserção de Dados de Alunos ---------------------------------------------------------------

while True:

    contador += 1
    notas_aluno = list()
    dados_aluno = list()
       
    nome_aluno = str(input(f'Digite o nome do(a) {contador}º aluno(a): ')).strip().capitalize()
    while nome_aluno.isnumeric() == True or nome_aluno == '':
        nome_aluno = str(input(f'Digite um nome válido para o(a) {contador}º aluno(a): ')).strip().capitalize()

    for i in range(1, 3):
        nota = input(f'Digite a {i}ª nota do(a) {nome_aluno}: ').strip()
        while nota.isnumeric() == False or nota == '':
            nota = input(f'Valor anterior inválido. Digite a {i}ª nota do(a) {nome_aluno} corretamente: ').strip()
        notas_aluno.append(float(nota))

    print(f'\n{'=' * 60}\n')

    dados_aluno.append(nome_aluno)
    dados_aluno.append(notas_aluno)
    lista_dados_alunos.append(dados_aluno[:])

    continuar = str(input('Deseja continuar? (S/N): ')).strip().upper()

    if continuar == 'S':
        print(f'\n{'=' * 60}\n')
        continue
    elif continuar == 'N':
        print(f'\n{'=' * 60}\n')
        break
    else:
        while continuar not in ('S', 'N'):
            continuar = str(input('Digite S ou N. Deseja continuar? (S/N): ')).strip().upper()
        print(f'\n{'=' * 60}\n')

# -------------------------------------------------------------------------------------------------------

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

while True:

    contador += 1
       
    nome_aluno = str(input(f'Digite o nome do(a) {contador}º aluno(a): ')).strip().capitalize()
    while nome_aluno.isnumeric() == True or nome_aluno == '':
        nome_aluno = str(input(f'Digite um nome válido para o(a) {contador}º aluno(a): ')).strip().capitalize()

    for i in range(1, 3):
        nota = input(f'Digite a {i}ª nota do(a) {nome_aluno}: ').strip()
        while nota.isnumeric() == False or nota == '':
            nota = input(f'Valor anterior inválido. Digite a {i}ª nota do(a) {nome_aluno} corretamente: ').strip()
        notas_aluno.append(float(nota))

    print(f'\n{'=' * 60}\n')

    dados_aluno.append(nome_aluno)
    dados_aluno.append(notas_aluno)
    lista_dados_alunos.append(dados_aluno[:])

    continuar = str(input('Deseja continuar? (S/N): ')).strip().upper()

    if continuar == 'S':
        print(f'\n{'=' * 60}\n')
        continue
    elif continuar == 'N':
        print(f'\n{'=' * 60}\n')
        break
    else:
        while continuar not in ('S', 'N'):
            continuar = str(input('Digite S ou N. Deseja continuar? (S/N): ')).strip().upper()
        print(f'\n{'=' * 60}\n')
