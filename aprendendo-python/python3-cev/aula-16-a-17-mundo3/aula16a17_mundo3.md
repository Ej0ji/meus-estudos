# Aula 16 a 17 do Curso Python 3 - Mundo 3

## Sumário

- [Aula 16 - Tuplas + Exercícios 72 a 77](#aula-16---tuplas--exercícios-72-a-77)
  - [O que são Variáveis Compostas](#o-que-são-variáveis-compostas)
  - [Tuplas em Python](#tuplas-em-python)
  - [Sintaxe e Criação de Tuplas](#sintaxe-e-criação-de-tuplas)
  - [Indexação e Fatiamento](#indexação-e-fatiamento)
  - [Percorrendo uma Tupla](#percorrendo-uma-tupla)
  - [Métodos e Operações Úteis](#métodos-e-operações-úteis)
  - [Imutabilidade das Tuplas](#imutabilidade-das-tuplas)
  - [Relação com os Exercícios 72 a 77](#relação-com-os-exercícios-72-a-77)
- [Aula 17 - Listas (Parte 1)](#aula-17---listas-parte-1)
  - [O Conceito de Lista](#o-conceito-de-lista)
  - [Criação de Listas](#criação-de-listas)
  - [Indexação e Fatiamento](#indexação-e-fatiamento-1)
  - [Percorrendo uma Lista](#percorrendo-uma-lista)
  - [Adicionando Elementos](#adicionando-elementos)
  - [Removendo Elementos](#removendo-elementos)
  - [Ordenando e Analisando Listas](#ordenando-e-analisando-listas)
  - [Copiando Listas](#copiando-listas)
  - [Listas ou Tuplas](#listas-ou-tuplas)
  - [Relação com os Exercícios 78 a 83](#relação-com-os-exercícios-78-a-83)

---

## Aula 16 - Tuplas + Exercícios 72 a 77

Nesta aula, começamos a estudar as **variáveis compostas** do Python. Elas permitem armazenar vários valores dentro de uma única variável, em vez de criar uma variável separada para cada dado. Nossa primeira estrutura composta será a **tupla**.

> Vídeo de referência: [Curso Python #16 - Tuplas](https://youtu.be/0LB3FSfjvao?si=meDOfwkvti3bT8rP)

### O que são Variáveis Compostas

Até agora, trabalhamos principalmente com variáveis simples, que armazenam um único valor:

```python
lanche = 'hambúrguer'
preco = 10.50
```

Uma variável composta pode guardar uma coleção de valores relacionados:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')
```

Os principais tipos de variáveis compostas estudados no curso são tuplas, listas e dicionários. Nesta aula, o foco é nas **tuplas**:

- são **sequências ordenadas**;
- os elementos são separados por vírgulas;
- cada elemento possui uma posição chamada índice;
- a tupla é **imutável**, ou seja, não pode ser alterada depois de criada;
- podem armazenar elementos de tipos diferentes.

---

### Tuplas em Python

Uma tupla é representada principalmente por parênteses, embora os parênteses possam ser omitidos em algumas situações. Os elementos ficam separados por vírgulas.

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')
```

Os elementos dessa tupla são:

| Índice | Elemento |
|---|---|
| `0` | `'hambúrguer'` |
| `1` | `'suco'` |
| `2` | `'pizza'` |
| `3` | `'pudim'` |

Tuplas também podem conter valores misturados:

```python
pessoa = ('Gustavo', 39, 1.75, 'M')
```

Nesta tupla, existem uma string, um inteiro, um número real e outra string.

Para criar uma tupla com apenas um elemento, a vírgula final é obrigatória:

```python
unitaria = ('valor',)
```

Sem a vírgula, `('valor')` é apenas uma string entre parênteses:

```python
nao_e_tupla = ('valor')
print(type(nao_e_tupla))  # <class 'str'>
```

---

### Sintaxe e Criação de Tuplas

Existem duas formas comuns de criar tuplas:

```python
# Com parênteses
numeros = (1, 2, 3, 4)

# Sem parênteses
cores = 'azul', 'verde', 'amarelo'
```

Uma tupla vazia pode ser criada assim:

```python
vazia = ()
```

A função `len()` informa a quantidade de elementos:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')
print(len(lanche))  # 4
```

---

### Indexação e Fatiamento

Assim como nas strings, os elementos das tuplas são acessados por índices. A contagem começa em `0`.

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

print(lanche[0])   # hambúrguer
print(lanche[2])   # pizza
print(lanche[-1])  # pudim
print(lanche[-2])  # pizza
```

O índice negativo começa pelo final da tupla: `-1` representa o último elemento, `-2` o penúltimo e assim por diante.

O fatiamento permite obter uma parte da tupla:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

print(lanche[1:3])   # ('suco', 'pizza')
print(lanche[:2])    # ('hambúrguer', 'suco')
print(lanche[2:])    # ('pizza', 'pudim')
print(lanche[::2])   # ('hambúrguer', 'pizza')
print(lanche[::-1])  # ('pudim', 'pizza', 'suco', 'hambúrguer')
```

No fatiamento, o índice inicial é incluído e o índice final é excluído:

```python
lanche[1:3]
```

Nesse exemplo, são exibidos os elementos dos índices `1` e `2`, mas não o elemento do índice `3`.

---

### Percorrendo uma Tupla

Podemos percorrer todos os elementos de uma tupla com o laço `for`.

#### Percorrendo os elementos

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

for item in lanche:
    print(item)
```

#### Percorrendo índices e elementos

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

for posicao in range(0, len(lanche)):
    print(f'Elemento {lanche[posicao]} na posição {posicao}')
```

Também podemos pedir ao Python para informar a posição de cada elemento usando `enumerate()`:

```python
for posicao, item in enumerate(lanche):
    print(f'Na posição {posicao}, temos {item}')
```

> **Observação:** quando usamos dois itens antes do `in`, como `for posicao, item in enumerate(lanche):`, a função `enumerate()` entrega, a cada repetição, uma tupla com a posição e o elemento. O primeiro item (`posicao`) recebe o índice e o segundo (`item`) recebe o valor correspondente.

---

### Métodos e Operações Úteis

Tuplas podem ser somadas, gerando uma nova tupla formada pela união das duas:

```python
numeros_a = (1, 2, 3)
numeros_b = (4, 5, 6)

numeros = numeros_a + numeros_b
print(numeros)  # (1, 2, 3, 4, 5, 6)
```

Elas também podem ser repetidas:

```python
print(('Teste',) * 3)
# ('Teste', 'Teste', 'Teste')
```

O método `count()` informa quantas vezes um elemento aparece:

```python
numeros = (1, 2, 2, 3, 2)
print(numeros.count(2))  # 3
```

O método `index()` informa a posição da primeira ocorrência de um elemento:

```python
cores = ('verde', 'azul', 'amarelo', 'azul')
print(cores.index('azul'))  # 1
```

Para localizar uma ocorrência dentro de uma faixa, podemos usar o índice inicial:

```python
cores = ('verde', 'azul', 'amarelo', 'azul')
print(cores.index('azul', 2))  # 3
```

O operador `in` verifica se um valor pertence à tupla:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

if 'pizza' in lanche:
    print('Tem pizza na tupla.')
```

A função `sorted()` organiza os elementos e retorna uma lista:

```python
numeros = (8, 2, 5, 1)
print(sorted(numeros))  # [1, 2, 5, 8]
print(type(sorted(numeros)))  # <class 'list'>
```

---

### Imutabilidade das Tuplas

Depois de criada, uma tupla não pode receber novos elementos, remover elementos ou substituir valores:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')

# Isso gera um erro:
# lanche[1] = 'refrigerante'
```

A execução acima causa `TypeError`, pois tuplas não são mutáveis.

É possível apagar uma tupla inteira da memória com `del`:

```python
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')
del lanche
```

Depois de executar `del lanche`, o nome `lanche` não estará mais disponível no programa.

#### Tupla ou lista?

Use uma **tupla** quando os dados não precisarão mudar depois da criação. Use uma **lista** quando será necessário adicionar, remover ou modificar elementos.

| Característica | Tupla | Lista |
|---|---|---|
| Sintaxe | `(item1, item2)` | `[item1, item2]` |
| Pode ser alterada | Não | Sim |
| Uso comum | Dados fixos | Dados que precisam mudar |

---

### Relação com os Exercícios 72 a 77

Os exercícios desta aula desenvolvem o uso de tuplas em situações práticas:

- <a href="./exe072.py">Exercício 72</a>
- <a href="./exe073.py">Exercício 73</a>
- <a href="./exe074.py">Exercício 74</a>
- <a href="./exe075.py">Exercício 75</a>
- <a href="./exe076.py">Exercício 76</a>
- <a href="./exe077.py">Exercício 77</a>

Ao resolver os exercícios, pratique:

- criação e indexação de tuplas;
- uso de `len()`, `count()` e `index()`;
- uso de `for` e `enumerate()`;
- fatiamento e ordenação;
- identificação de elementos e posições;
- diferença entre tuplas, listas e strings.

---

## Aula 17 - Listas (Parte 1)

Nesta aula, estudamos as **listas**, outra variável composta do Python. Diferentemente das tuplas, as listas são **mutáveis**: seus elementos podem ser adicionados, removidos, substituídos ou reorganizados depois da criação.

> Vídeo de referência: [Curso Python #17 - Listas (Parte 1)](https://youtu.be/N1hTsbW50eM?si=l3GSf4WZOi19y_M1)

### O Conceito de Lista

Uma lista representa uma sequência ordenada de valores. Ela pode conter números, textos, valores lógicos ou dados misturados:

```python
lista = [2, 5, 9, 1]
```

Assim como nas tuplas, o primeiro elemento está na posição `0`. As listas são escritas com **colchetes** (`[]`) e os elementos são separados por vírgulas.

Uma lista vazia pode ser criada com `[]`:

```python
valores = []
```

---

### Criação de Listas

É possível criar uma lista diretamente:

```python
nomes = ['Ana', 'Bruno', 'Carla']
numeros = [1, 2, 3, 4, 5]
dados = ['Maria', 25, 1.68, True]
```

Também podemos criar uma lista a partir de uma sequência produzida pelo `range()`:

```python
valores = list(range(4, 11, 2))
print(valores)  # [4, 6, 8, 10]
```

O conteúdo inicial de uma lista pode ser preenchido por uma entrada do usuário:

```python
valores = []

for contador in range(0, 5):
    valores.append(int(input('Digite um valor: ')))

print(valores)
```

---

### Indexação e Fatiamento

Os elementos de uma lista podem ser acessados pelos índices positivos ou negativos:

```python
valores = [8, 2, 5, 4, 9]

print(valores[0])   # 8
print(valores[2])   # 5
print(valores[-1])  # 9
print(valores[-2])  # 4
```

Os índices negativos começam pelo último elemento: `-1` representa o último, `-2` representa o penúltimo e assim por diante.

Também podemos obter partes da lista por fatiamento:

```python
print(valores[1:3])   # [2, 5]
print(valores[:3])    # [8, 2, 5]
print(valores[2:])    # [5, 4, 9]
print(valores[::2])   # [8, 5, 9]
print(valores[::-1])  # [9, 4, 5, 2, 8]
```

As posições podem ser alteradas diretamente:

```python
valores = [8, 2, 5, 4, 9]
valores[2] = 3
print(valores)  # [8, 2, 3, 4, 9]
```

---

### Percorrendo uma Lista

Para mostrar apenas os elementos:

```python
valores = [8, 2, 5, 4, 9]

for valor in valores:
    print(valor)
```

Para percorrer também as posições:

```python
for posicao, valor in enumerate(valores):
    print(f'Na posição {posicao}, encontramos o valor {valor}')
```

A função `len()` informa a quantidade de elementos:

```python
print(len(valores))  # 5
```

---

### Adicionando Elementos

O método `append()` adiciona um elemento ao final da lista:

```python
valores = [8, 2, 5]
valores.append(7)
print(valores)  # [8, 2, 5, 7]
```

O método `insert()` recebe a posição e o valor que serão inseridos:

```python
valores.insert(1, 10)
print(valores)  # [8, 10, 2, 5, 7]
```

Ao inserir em uma posição já ocupada, o elemento anterior e os seguintes são deslocados para a direita. O `append()` sempre adiciona no final.

---

### Removendo Elementos

O comando `del` remove um elemento pela posição:

```python
valores = [8, 2, 5, 7]
del valores[2]
print(valores)  # [8, 2, 7]
```

Também é possível remover a última posição do `del`:

```python
del valores[-1]
print(valores)
```

O método `pop()` remove e retorna o elemento indicado:

```python
valores = [8, 2, 5, 7]
print(valores.pop())   # 7
print(valores)         # [8, 2, 5]
```

Sem índice, `pop()` remove o último elemento. Informando uma posição, é possível remover outro elemento:

```python
valores.pop(1)
print(valores)  # [8, 5]
```

Já o método `remove()` recebe o **valor** e remove a primeira ocorrência encontrada:

```python
valores = [8, 2, 5, 2]
valores.remove(2)
print(valores)  # [8, 5, 2]
```

Para evitar um erro ao remover um valor que pode não existir, é possível verificar antes com `in`:

```python
if 2 in valores:
    valores.remove(2)
```

---

### Ordenando e Analisando Listas

O método `sort()` organiza os elementos dentro da própria lista:

```python
valores = [8, 2, 5, 4, 9]

valores.sort()
print(valores)  # [2, 4, 5, 8, 9]

valores.sort(reverse=True)
print(valores)  # [9, 8, 5, 4, 2]
```

Ao contrário de `sort()`, a função `sorted()` retorna uma nova lista ordenada sem alterar diretamente a original:

```python
valores = [8, 2, 5]
nova_lista = sorted(valores)

print(valores)      # [8, 2, 5]
print(nova_lista)   # [2, 5, 8]
```

Os métodos e funções úteis nesta parte da aula incluem:

| Recurso | Uso |
|---|---|
| `len(lista)` | Quantidade de elementos |
| `lista.append(valor)` | Adiciona um elemento no final |
| `lista.insert(posicao, valor)` | Insere em uma posição específica |
| `lista.pop()` | Remove e retorna o último elemento |
| `lista.pop(posicao)` | Remove e retorna o elemento da posição |
| `lista.remove(valor)` | Remove a primeira ocorrência do valor |
| `lista.sort()` | Ordena a lista em ordem crescente |
| `lista.sort(reverse=True)` | Ordena a lista em ordem decrescente |
| `valor in lista` | Verifica se o valor existe na lista |
| `lista.index(valor)` | Retorna a primeira posição encontrada |

---

### Copiando Listas

Não devemos atribuir uma lista a outra variável usando apenas `=`, pois ambas passarão a apontar para os mesmos dados:

```python
lista_a = [2, 3, 4]
lista_b = lista_a
lista_b[0] = 99

print(lista_a)  # [99, 3, 4]
print(lista_b)  # [99, 3, 4]
```

Para criar uma cópia independente, podemos utilizar o fatiamento completo:

```python
lista_a = [2, 3, 4]
lista_b = lista_a[:]

lista_b[0] = 99

print(lista_a)  # [2, 3, 4]
print(lista_b)  # [99, 3, 4]
```

Outro recurso de cópia é o método `copy()`:

```python
lista_b = lista_a.copy()
```

---

### Listas ou Tuplas

| Característica | Lista | Tupla |
|---|---|---|
| Sintaxe | `[item1, item2]` | `(item1, item2)` |
| Pode ser alterada | Sim | Não |
| Uso comum | Coleções dinâmicas | Dados fixos |
| Métodos principais | `append()`, `insert()`, `pop()`, `remove()`, `sort()` | `count()`, `index()` |

Antes de escolher uma estrutura, considere se os dados precisarão mudar durante a execução do programa.

---

### Relação com os Exercícios 78 a 83

Nesta etapa da aula, pratique especialmente:

- criação e preenchimento de listas;
- uso de índices positivos e negativos;
- utilização de `append()` e `insert()` para adicionar elementos;
- uso de `del`, `pop()` e `remove()` para retirar elementos;
- ordenação com `sort()` e `sorted()`;
- percorrimento de listas com `for` e `enumerate()`;
- cópia independente de uma lista;
- diferença entre listas mutáveis e tuplas imutáveis.

Para aprofundamento prático, consulte:

- <a href="./exe078.py">Exercício 78</a>
- <a href="./exe079.py">Exercício 79</a>
- <a href="./exe080.py">Exercício 80</a>
- <a href="./exe081.py">Exercício 81</a>
- <a href="./exe082.py">Exercício 82</a>
- <a href="./exe083.py">Exercício 83</a>

---

**Navegação:** <a href="../aula-14-a-15-mundo2/aula14a15_mundo2.md">← Aula anterior - Mundo 2 - Aula 14 a 15</a> | Próxima aula - Mundo 3 - Aula 18 a 19 →