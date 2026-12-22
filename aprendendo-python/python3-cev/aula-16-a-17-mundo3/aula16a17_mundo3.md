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
- [Aula 17 - Listas (Parte 2)](#aula-17---listas-parte-2)
  - [Listas Compostas](#listas-compostas)
  - [Estrutura de uma Lista Composta](#estrutura-de-uma-lista-composta)
  - [Percorrendo Listas Compostas](#percorrendo-listas-compostas)
  - [Preenchendo uma Lista Composta](#preenchendo-uma-lista-composta)
  - [Cópia de Dados com Fatiamento](#cópia-de-dados-com-fatiamento)
  - [Analisando Dados](#analisando-dados)
  - [Relação com os Exercícios 84 a 89](#relação-com-os-exercícios-84-a-89)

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

“Ordenada” significa que os elementos mantêm uma sequência e posições definidas; não significa que estejam classificados por valor. Por exemplo, em `(8, 2, 5)`, o `8` continua na posição `0`, mesmo que não seja o menor número.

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

Os elementos podem ser acessados pela posição, mas a ordem é importante: cada índice identifica um elemento específico. Um índice que não existe (por exemplo, `pessoa[4]`) causa `IndexError`.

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

Também é possível atribuir os elementos de uma tupla a variáveis em uma única operação, na mesma ordem:

```python
nome, idade = ('Ana', 20)
print(nome)   # Ana
print(idade)  # 20
```

O número de variáveis precisa corresponder ao número de elementos da tupla.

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

O formato geral é `tupla[inicio:fim:passo]`. No fatiamento, o índice inicial é incluído e o índice final é excluído; o passo define de quantas posições avançar. Se algum desses valores for omitido, o Python usa o início, o fim ou o passo padrão. O resultado do fatiamento continua sendo uma tupla:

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

> **Observação — funções e métodos:** Ambos são recursos prontos do Python e são chamados com parênteses, mas a forma de chamada é diferente. Uma **função** é chamada pelo próprio nome e recebe o dado como argumento, como em `len(lanche)` ou `sorted(numeros)`. Um **método** é associado a um tipo de dado e é chamado depois do valor, com um ponto, como em `lanche.count('suco')` ou `cores.index('azul')`. Em resumo: `funcao(dado)` versus `dado.metodo()`. A criação de funções próprias será estudada mais adiante.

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

Se o elemento não aparecer, `count()` retorna `0`.

O método `index()` informa a posição da primeira ocorrência de um elemento:

```python
cores = ('verde', 'azul', 'amarelo', 'azul')
print(cores.index('azul'))  # 1
```

O índice retornado começa em `0`. Se o valor não estiver presente (ou não aparecer na faixa pesquisada), `index()` causa `ValueError`.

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

Essa imutabilidade impede substituir, acrescentar ou remover elementos da tupla. Ela não impede que uma variável receba outra tupla:

```python
cores = ('azul', 'verde')
cores = ('vermelho', 'amarelo')  # a variável agora referencia outra tupla
```

Se um elemento da tupla for, por si só, um objeto mutável (como uma lista), esse objeto ainda pode ser modificado; o que não pode mudar é a composição da tupla:

```python
dados = ([1, 2], 'A')
dados[0].append(3)  # permitido: modifica a lista dentro da tupla
# dados[0] = [4, 5]  # TypeError: tentaria substituir um elemento da tupla
```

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

Uma lista representa uma sequência de valores ordenados em que cada elemento ocupa uma posição definida. Nesse contexto, **ordenada não quer dizer que os valores estejam classificados do menor para o maior**: quer dizer que a lista mantém uma ordem de elementos, e cada um pode ser localizado pelo seu índice. Por exemplo, em `[2, 5, 9, 1]`, o `2` está na posição `0`, o `5` na posição `1` e assim por diante. A lista continua nessa ordem mesmo que os números não estejam em ordem crescente.

Essa sequência pode ser alterada — por exemplo, ao inserir um elemento em uma posição específica ou ao usar `sort()` para classificar os valores. A lista também pode conter números, textos, valores lógicos ou dados misturados:

```python
lista = [2, 5, 9, 1]

print(lista[0])  # 2: o elemento que está na primeira posição
print(lista[3])  # 1: o elemento que está na quarta posição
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
print(valores[::2])   # [8, 5, 9] - percorre a lista do início ao fim, avançando de 2 em 2 posições
print(valores[::-1])  # [9, 4, 5, 2, 8] - percorre a lista de trás para frente, usando passo -1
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

`append()` é um método de lista que acrescenta **um elemento no final**. Ele altera a própria lista e não cria outra. O valor passado é tratado como um único elemento; por exemplo, passar outra lista para `append()` adiciona essa lista inteira como um item:

```python
valores = [8, 2, 5]
valores.append(7)
print(valores)  # [8, 2, 5, 7]

valores.append([10, 11])
print(valores)  # [8, 2, 5, 7, [10, 11]]
```

`insert(posicao, valor)` também acrescenta um elemento, mas na posição indicada. O primeiro argumento é o índice onde o novo item deve entrar; o segundo é o próprio item. Os elementos que já ocupavam essa posição e as seguintes são deslocados para a direita:

```python
valores = [8, 2, 5, 7]
valores.insert(1, 10)
print(valores)  # [8, 10, 2, 5, 7]
```

Use `append()` quando quiser incluir no final e `insert()` quando precisar escolher a posição.

---

### Removendo Elementos

`del` é um comando da linguagem, não um método da lista. Ele apaga o elemento indicado pelo índice e altera a lista original; não devolve o elemento removido. Também pode apagar uma faixa de posições usando um fatiamento:

```python
# Os valores serão deletados em sequência
valores = [8, 2, 5, 7]
del valores[2]
print(valores)  # [8, 2, 7]

del valores[-1]
print(valores)  # [8, 2]

del valores[0:1]
print(valores)  # [2]
```

`pop()` remove um elemento da lista **e retorna o valor removido**. Sem argumento, remove o último; com um índice, remove a posição indicada. Isso permite guardar ou usar o item depois de removê-lo:

```python
# Os valores serão popados em sequência
valores = [8, 2, 5, 7]
ultimo = valores.pop()
print(ultimo)   # 7
print(valores)  # [8, 2, 5]
```

Por exemplo, `pop(1)` remove e retorna o elemento do índice `1`. A lista precisa conter a posição informada; caso contrário, Python gera um erro (`IndexError`).

```python
# lista 'valores' aqui é continuação da lista acima
removido = valores.pop(1)
print(removido)  # 2
print(valores)   # [8, 5]
```

`remove(valor)` procura pelo **valor** informado e apaga sua primeira ocorrência. Diferentemente de `pop()`, recebe um valor, não um índice, e não retorna o item removido:

```python
valores = [8, 2, 5, 2]
valores.remove(2)
print(valores)  # [8, 5, 2]
```

Se o valor não estiver na lista, `remove()` gera um erro (`ValueError`). Quando a presença do item não é garantida, verifique antes com `in`:

```python
if 2 in valores:
    valores.remove(2)
```

---

### Ordenando e Analisando Listas

`sort()` organiza os elementos **na própria lista** (ordem crescente por padrão) e, portanto, modifica a sequência original. Com `reverse=True`, coloca os itens em ordem decrescente. O método altera a lista e retorna `None`; não use seu retorno como se fosse uma nova lista:

```python
valores = [8, 2, 5, 4, 9]

valores.sort()
print(valores)  # [2, 4, 5, 8, 9]

valores.sort(reverse=True)
print(valores)  # [9, 8, 5, 4, 2]
```

`sorted()` é uma função, não um método da lista. Ela recebe uma sequência e devolve **uma nova lista ordenada**, preservando a sequência original. Também aceita `reverse=True` para produzir a ordem decrescente:

```python
valores = [8, 2, 5]
nova_lista = sorted(valores)

print(valores)      # [8, 2, 5]
print(nova_lista)   # [2, 5, 8]
print(sorted(valores, reverse=True))  # [8, 5, 2]
```

Em resumo: use `sort()` para reorganizar a lista existente; use `sorted()` quando quiser obter uma versão ordenada sem modificar a original.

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

O método `copy()` cria e retorna uma nova lista externa. A cópia é **superficial** porque os elementos que já são objetos mutáveis, como listas internas, não são copiados: a original e a cópia continuam apontando para esses mesmos objetos internos.

```python
original = [['Ana', 20], ['Bia', 25]]
copia = original.copy()

# Troca um elemento da lista externa: só a cópia é alterada
copia[0] = ['Caio', 18]

# Altera uma lista interna compartilhada: a mudança aparece nas duas
copia[1][1] = 26

print(original)  # [['Ana', 20], ['Bia', 26]]
print(copia)     # [['Caio', 18], ['Bia', 26]]
```

Assim, a lista externa `copia` é independente — por isso substituir `copia[0]` não altera `original[0]`. Porém, `original[1]` e `copia[1]` são a mesma lista interna; ao mudar a idade de Bia por uma delas, a alteração aparece nas duas. Para listas de valores imutáveis, como números ou textos, essa diferença normalmente não é perceptível.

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

## Aula 17 - Listas (Parte 2)

Nesta segunda parte da aula, usamos listas compostas para organizar dados relacionados dentro de uma estrutura principal. Esse recurso é útil quando precisamos representar registros, como nome e idade, ou construir matrizes e boletins.

> Vídeo de referência: [Curso Python #17 - Listas (Parte 2)](https://youtu.be/YV_JQmZNFsk?si=_ji-feeb_sfEbbE)

### Listas Compostas

Uma lista composta é uma lista que possui outras listas como elementos:

```python
pessoas = [
    ['Pedro', 25],
    ['Maria', 19],
    ['João', 32]
]
```

No exemplo acima, cada item de `pessoas` representa um registro com dados relacionados. A lista externa controla os registros e as listas internas guardam os dados de cada registro.

### Estrutura de uma Lista Composta

Usamos dois índices para acessar os dados:

```python
print(pessoas[0])     # ['Pedro', 25]
print(pessoas[0][0])  # Pedro
print(pessoas[1][1])  # 19
print(pessoas[2][0])  # João
```

O primeiro índice indica o registro dentro da lista principal. O segundo índice indica o dado dentro da lista interna.

### Percorrendo Listas Compostas

O `for` percorre os registros da lista externa:

```python
for pessoa in pessoas:
    print(pessoa)
```

Também podemos acessar diretamente os dados de cada registro:

```python
for pessoa in pessoas:
    print(f'Nome: {pessoa[0]}')
    print(f'Idade: {pessoa[1]}')
```

Para percorrer todos os valores internos, podemos usar um laço dentro de outro:

```python
for pessoa in pessoas:
    for dado in pessoa:
        print(dado)
```

### Preenchendo uma Lista Composta

Para cadastrar vários registros, usamos uma lista temporária e depois copiamos seu conteúdo para a lista principal:

```python
galera = []
dado = []

for contador in range(3):
    dado.append(input('Nome: '))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()

print(galera)
```

A lista `dado` representa o registro temporário. O fatiamento `dado[:]` cria uma cópia antes de `dado.clear()` limpar o registro temporário.

Sem essa cópia, `galera` poderia apontar para a mesma lista temporária em todas as posições.

### Cópia de Dados com Fatiamento

Ao usar `=`, duas variáveis compartilham a mesma lista:

```python
lista_a = [2, 3, 4]
lista_b = lista_a

lista_b[0] = 99

print(lista_a)  # [99, 3, 4]
print(lista_b)  # [99, 3, 4]
```

O fatiamento completo cria uma lista externa independente:

```python
lista_a = [2, 3, 4]
lista_b = lista_a[:]

lista_b[0] = 99

print(lista_a)  # [2, 3, 4]
print(lista_b)  # [99, 3, 4]
```

Essa cópia é superficial: ela cria uma nova lista externa, mas não cria cópias profundas de listas internas. Para os registros simples desta aula, o uso de `[:]` é adequado.

### Analisando Dados

Podemos percorrer uma lista composta para contar, separar ou localizar dados:

```python
galera = [
    ['Ana', 20],
    ['Bruno', 17],
    ['Carla', 22],
    ['Diego', 15]
]

maiores = []
menores = []

for pessoa in galera:
    if pessoa[1] >= 18:
        maiores.append(pessoa[0])
    else:
        menores.append(pessoa[0])

print(f'Maiores de idade: {maiores}')
print(f'Menores de idade: {menores}')
```

Nessa estrutura, `pessoa[0]` contém o nome e `pessoa[1]` contém a idade.

### Relação com os Exercícios 84 a 89

Os exercícios desta parte trabalham listas que armazenam registros e dados em diferentes níveis. Ao resolvê-los, pratique a criação e o preenchimento de listas compostas, o uso de índices externos e internos, a cópia de registros com `[:]`, a filtragem e contagem de dados e a construção de matrizes e resultados organizados.

- <a href="./exe084.py">Exercício 84</a>
- <a href="./exe085.py">Exercício 85</a>
- <a href="./exe086.py">Exercício 86</a>
- <a href="./exe087.py">Exercício 87</a>
- <a href="./exe088.py">Exercício 88</a>
- <a href="./exe089.py">Exercício 89</a>

---

**Navegação:** <a href="../aula-14-a-15-mundo2/aula14a15_mundo2.md">← Aula anterior - Mundo 2 - Aula 14 a 15</a> | Próxima aula - Mundo 3 - Aula 18 a 19 →