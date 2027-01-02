# Exercício 80 - Aula 17
# Utilize as aspas triplas (''' ''') ou hashtag (#) para comentar e testar cada comando linha a linha.

# Criar um programa onde o usuário digite cinco valores numéricos.
# Cadastre-os diretamente em uma lista já na posição correta, sem usar sort().
# No final, mostre a lista ordenada na tela.

# -----------------------------------------------------------------------------

# --- Enunciado ---------------------------------------------------------------

print(f"{" Lista de Números Ordenada ":=^60}\n")

# --- Inicialização e Input de Dados ------------------------------------------

# list() - Aqui eu tinha descobeto que dava pra declarar uma variável usando funções de tipo,
# porém, o ideal é sempre declarar com literais, pois assim o valor desejado é declarado
# De forma rápida e eficiente. (Literais = valores diretos de tipos de dados).

lista_numeros = [] # -> Forma correta 

# --- Loop de Adição de Número a Lista ----------------------------------------

for i in range(5):

    numero = float(input(f"Digite o {i+1} número: "))

    if lista_numeros == []:
        lista_numeros.append(numero)

    elif numero <= lista_numeros[0]:
        lista_numeros.insert(0, numero)

    elif numero >= lista_numeros[-1]:
        lista_numeros.append(numero)

    else:
        indice_desc = 0
        while True:
            indice_desc += -1
            if numero >= lista_numeros[indice_desc]:
                lista_numeros.insert(indice_desc+1, numero)
                break

# --- Exibição de Resultados --------------------------------------------------

print(f"\n{"=" * 60}\n")
print(f"Lista Ordenada de Forma Crescente: {lista_numeros}")
print(f"\n{"=" * 60}\n")

# -----------------------------------------------------------------------------