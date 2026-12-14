# Aula 4 a 6 do Curso Python3 - Mundo 1

## Sumário

- [Aula 4 – Primeiros Comandos em Python3 + Exercício 0 + Desafios](#aula-4--primeiros-comandos-em-python3--exercício-0--desafios)
  - [Como Exibir uma Mensagem? - Função `print()`](#como-exibir-uma-mensagem---função-print)
  - [Concatenação e o Uso de Sinais](#concatenação-e-o-uso-de-sinais)
  - [Variáveis e Entrada de Dados Através de Funções `inputs()`](#variáveis-e-entrada-de-dados-através-de-funções-inputs)
  - [Relação com o Exercício 0 + Desafios](#relação-com-o-exercício-0--desafios)
- [Aula 5 - Instalando o PyCharm e o QPython3 + Exercícios 1 e 2](#aula-5---instalando-o-pycharm-e-o-qpython3--exercícios-1-e-2)
  - [Relação com os Exercícios 1 a 2](#relação-com-os-exercícios-1-a-2)
- [Aula 6 - Tipos Primitivos e Saída de Dados + Exercícios 3 e 4 + Desafios](#aula-6---tipos-primitivos-e-saída-de-dados--exercícios-3-e-4--desafios)
  - [Tipos Primitivos em Entradas e Saídas e *Type Casting* (Mudança de Tipos)](#tipos-primitivos-em-entradas-e-saídas-e-type-casting-mudança-de-tipos)
  - [Métodos de Verificação de Tipos (is...)](#métodos-de-verificação-de-tipos-is)
  - [Relação com os Exercícios 3 a 4](#relação-com-os-exercícios-3-a-4)

---
## Aula 4 – Primeiros Comandos em Python3 + Exercício 0 + Desafios

> Vídeo de referência: [Curso Python #04 - Primeiros comandos em Python3](https://youtu.be/31llNGKWDdo)

Esta aula abordará os conceitos e comandos bases de:

- Interação com usuário e exibição de mensagens
- Diferenças entre tipos de dados texto e números
- Concatenação
- Entrada de dados
- Variáveis e, brevemente, objetos

Então, antes de tudo poder exibir uma mensagem na tela, pode ser um bom ínicio de interação com programação.

```
OBS: Durante os exercícios é interessante observar que, para determinados problemas, os comandos ou conceitos apresentados durante as aulas não serão suficientes. Por isso é crucial pesquisar proativamente técnicas e conceitos, diferentes dos apresentados nas aulas, para resolver os exercícios a seguir.
```

---
### Como Exibir uma Mensagem? - Função `print()`

Para exibir mensagens, textos, resultados de cálculos e valores, pode-se utilizar a função `print()`

    *Observação: aqui já usamos funções prontas do Python, como `print()` e `input()`. Mais adiante, o curso explicará como criar nossas próprias funções.*

#### Exibição de Textos:

Tudo que for exibido com o intuito de expressar um texto deve estar entre aspas (no Python podem ser tanto aspas simples quanto duplas, porém o usual são as simples):

```python
print('Olá mundo')

Resultado: Olá mundo (string)
```

```python
print('7' + '4')

Resultado: 74 (string)
```

#### Exibição de Números e/ou Cálculos:

Tudo o que for exibido com o intuito de ser usado em cálculos ou números **não** deve conter aspas:

```python
print(7 + 4)

Resultado: 11 (int)
```

**Ideia central**:
O Python diferencia claramente:

- **Strings (texto)** → entre aspas

- **Números** → sem aspas

Essa diferença é essencial para evitar erros futuros.

---
### Concatenação e o Uso de Sinais

O conceito de concatenação é essencial dentro do mundo da programação e, como visto acima, por exemplo, é possível concatenar mensagens que serão retornadas ao usuário, porém existem alguns pontos de atenção sobre as formas de se realizar a concatenação:

#### Concatenação Utilizando o Símbolo de Adição '+':

O símbolo de adição '+' em Python, além de ser, um operador de adição entre números, também possui diversas funções e uma delas é a concatenação de texto com texto, exclusivamente. Isto é, é possível concatenar textos, se e somente se tudo for *string*.

```python
print('Olá' + 'mundo')

Resultado: Olá mundo
```

```python
print('7' + 7)

Resultado: # TypeError: can only concatenate str (not "int") to str
```
```python
print('7' + '7')

Resultado: '77'
```

#### Concatenação Utilizando Vírgula:

É o método mais seguro e versátil para concatenar dados de naturezas diferentes, pois concatena texto, número, etc.

```python
print('Olá', 'mundo')

Resultado: Olá mundo
```

```python
print('7', 7)

Resultado: 7 7 # (7 string 7 int)
```
```python
print('7', '7')

Resultado: 7 7 # (7 string 7 string)
```

---
### Variáveis e Entrada de Dados Através de Funções `inputs()`

#### O Que São Variáveis?

Além de exibir mensagens, um segundo ponto importante para se entender no começo do estudo de programação em Python é o de **variáveis**.

**O conceito de variáveis pode ser ilustrado como "espaços reservados na memória do computador" criados para armazenar dados temporariamente, e manipulá-los em tempo de execução de programas.**

Daí a importância destas variáveis. Uma vez que o objetivo final de todo e qualquer programa é manipular dados para gerar ações. Os dados podem ser definidos de forma prática, como sendo o 'sangue' de um programa.

#### Regras Sintáticas das Variáveis

Ao criar as tais variáveis, é preciso seguir algumas regras básicas para que seja possível definí-las com sucesso dentro de um programa.

**Sintaxe de Atribuição**: O símbolo de igual (=) em Python não significa igualdade matemática, mas sim um operador de atribuição (lê-se como "recebe"). Por exemplo, *nome = 'Guanabara'* significa que a variável nome está recebendo o texto 'Guanabara':

```Python
nome = 'Guanabara'
```

    Lembrete: Variáveis em Python são todas consideradas objetos. Esse conceito será melhor abordado ao avançar do curso

**Sintaxe de nomeação**: Para definir variáveis, é necessário que o nome delas:

- **Caracteres permitidos**: Use apenas letras (A-Z, a-z), números (0-9) e sublinhado (*underscore* _).

- **Início**: Não comece nomes com números. Sempre inicie com uma letra ou underscore.

- **Espaços e caracteres especiais**: Não utilize espaços, hifens, acentos ou símbolos especiais.

- **Palavras reservadas**: Não use palavras-chave que já possuem uma função na linguagem (ex: `if`, `for`, `print`, `while`).

- **Sensibilidade** (*Case Sensitive*): Nomes com letras maiúsculas e minúsculas são tratados como variáveis diferentes. Ex: idade <> Idade.

---
#### Atribuição de Variáveis Através de `input()`

Uma das possíveis formas de inserir dados em variáveis é a função `input()`. Com esta, é criado para o usuário, um local para inserir dados através do terminal.

```Python
nome = input('Escreva seu nome: ')

Resultado: Escreva seu nome: ____
```

---
### Relação com o Exercício 0 + Desafios

Para aprofundamento prático, consulte:

- <a href="./exe000.py">Exercício 0</a>
- <a href="./dsfs_aula4.py">Desafios</a>

Esses exercícios ajudam a consolidar o uso inicial de variáveis, entrada de dados e a lógica básica de interação com o usuário. Eles são uma boa forma de colocar em prática os primeiros conceitos vistos na aula, especialmente o uso da função `input()` e o entendimento de como um programa pode receber e processar informações.

## Aula 5 - Instalando o *PyCharm* e o *QPython3* + Exercícios 1 e 2

> Vídeo de referência: [Curso Python #05 - Instalando o PyCharm e o QPython3](https://youtu.be/ElRd0cbXIv4)

Para facilitar o aprendizado em Python, a instalação de uma *IDE* (*Integrated Development Environment*) otimizada para o desenvolvimento na linguagem Python, é de grande ajuda!

Verifique a documentação no [site da JetBrains para instalar o PyCharm](https://www.jetbrains.com/pycharm/).

---
### Relação com os Exercícios 1 a 2

Para aprofundamento prático, consulte:

- <a href="./exe001.py">Exercício 1</a>
- <a href="./exe002.py">Exercício 2</a>

Esses exercícios complementam a prática inicial com o Python, reforçando a ideia de como escrever pequenos programas, testar comandos e observar o comportamento das instruções em tempo de execução. Eles ajudam a fortalecer a confiança do estudante ao começar a construir soluções simples e direto no terminal.

## Aula 6 - Tipos Primitivos e Saída de Dados + Exercícios 3 e 4 + Desafios

> Vídeo de referência: [Curso Python #06 - Tipos Primitivos e Saída de Dados](https://youtu.be/hdDHg1p3YVc)

Como visto na aula 4, variáveis recebem valores, valores esses que são definidos por tipos.

Então, além de receber os dados é possível definir qual será o tipo de dado do valor inserido. Por padrão todo valor inserido na função `input()` é do tipo *string*: 

```Python
# Verificar o tipo da variável usando função 'type()'.

n1 = input('Digite um valor: ') # -> 4
print(type(n1))

Resultado: <class 'str'>
```

Porém é possível redefinir os tipos desses valores.

---
### Tipos Primitivos em Entradas e Saídas e *Type Casting* (Mudança de Tipos)

Antes de iniciar as mudanças de tipo de dados é preciso, obviamente, entender quais são os tipos primitivos. Aqui vão os mais comuns e usuais:

- `int` (Inteiros): Valores numéricos sem casas decimais, positivos ou negativos (ex: 7, -4, 0);
- `float` (Flutuantes/Reais): Números com ponto flutuante ou casas decimais (ex: 4.5, 0.075, -15.22).
- `bool` (Booleanos): Valores lógicos que aceitam apenas dois estados: verdadeiro (True) ou falso (False).
- `str` (*Strings*): Cadeias de caracteres delimitadas por aspas simples ou duplas (ex: 'Olá', "3.5").

Para cada um dos tipos acima, é possível realizar uma mudança de tipo específica utilizando funções de *type casting*:

```Python
num1 = int(input('Insira um número: '))

Resultado: Insira um número: 3 -> 3 (tipo str para int)
```

```Python
num1 = str(input('Insira um número: '))

Resultado: Insira um número: 3 -> 3 (mantém o tipo str)
```

```Python
num1 = float(input('Insira um número: '))

Resultado: Insira um número: 3.0 -> 3.0 (tipo str para float)
```

```Python
num1 = bool(input('Insira um número: '))

Resultado: Insira um número: 3 -> (True) (tipo str para bool)
# A função 'bool()' considera como 'True' qualquer valor existente e 'False' para o contrário, nesse caso.
```

---
### Métodos de Verificação de Tipos (is...)

Em casos, onde o objetivo é identificar de forma condicional (condicionais serão vistos mais a frente no curso) as saídas e tipos de variáveis, existem diversos métodos de verificação.

Aqui aparece a diferença entre uma **função** e um **método**. A função é chamada pelo nome e recebe o dado entre parênteses, como `type(valor)`. O método é chamado a partir de um valor ou objeto, usando um ponto, como `texto.isnumeric()`. Ambos podem receber argumentos e produzir um resultado; o formato da chamada ajuda a reconhecer a diferença.

Os métodos de verificação de tipos (is...) são testes lógicos nativos do Python para descobrir as propriedades do valor digitado, usando objetos de *string*:

- `.isnumeric()`: Verifica se o valor pode ser convertido para um número.
- `.isalpha()`: Valida se o conteúdo é estritamente alfabético (letras).
- `.isalnum()`: Confirma se o valor é alfanumérico (contém letras e/ou números).

---
### Relação com os Exercícios 3 a 4

Para aprofundamento prático, consulte:

- <a href="./exe003.py">Exercício 3</a>
- <a href="./exe004.py">Exercício 4</a>
- <a href="./dsfs_aula6.py">Desafios</a>

Esses exercícios ajudam a consolidar o uso de entrada e saída de dados, além de introduzir noções básicas de manipulação de tipos e transformação de valores. Eles são importantes porque mostram como o Python pode receber informações do usuário e tratá-las de formas diferentes, dependendo do contexto do problema.

---
---

**Navegação:** <a href="../aula-01-a-03-mundo1/aula01a03_mundo1.md">← Aula anterior - Mundo 1 - Aula 1 a 3</a> | <a href="../aula-07-a-09-mundo1/aula07a09_mundo1.md">Próxima aula - Mundo 1 - Aula 7 a 9 →</a>