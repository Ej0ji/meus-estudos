# Aula 16 do Curso Python 3 - Mundo 3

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

**Navegação:** <a href="../aula-14-a-15-mundo2/aula14a15_mundo2.md">← Aula anterior - Mundo 2 - Aula 14 a 15</a> | Próxima aula - Mundo 3 - Aula 18 a 19 →