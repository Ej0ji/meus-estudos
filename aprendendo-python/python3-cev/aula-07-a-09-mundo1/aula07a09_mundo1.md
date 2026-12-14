# Aula 7 a 9 do Curso Python 3 - Mundo 1

## Sumário

- [Aula 7 - Operadores Aritméticos + Formatação Avançada de `Print()` + Exercícios 5 a 15](#aula-7---operadores-aritméticos--formatação-avançada-de-print--exercícios-5-a-15)
  - [Introdução aos Operadores Aritméticos](#introdução-aos-operadores-aritméticos)
  - [Ordem de Precedência](#ordem-de-precedência)
  - [Operações com *Strings* e Recursos Especiais do Python](#operações-com-strings-e-recursos-especiais-do-python)
  - [Formatação Avançada de Saída (*Print*)](#formatação-avançada-de-saída-print)
  - [Relação com os Exercícios 5 a 15](#relação-com-os-exercícios-5-a-15)
- [Aula 8 - Utilizando Módulos + Exercícios 16 a 20 + Desafios](#aula-8---utilizando-módulos--exercícios-16-a-20--desafios)
  - [Introdução ao Uso de Módulos](#introdução-ao-uso-de-módulos)
  - [Por Que Usar Módulos?](#por-que-usar-módulos)
  - [Formas de Importação de Módulos](#formas-de-importação-de-módulos)
  - [Módulos Nativos](#módulos-nativos)
  - [Módulos Externos e a Comunidade PyPI](#módulos-externos-e-a-comunidade-pypi)
  - [Como Descobrir o Que um Módulo Oferece](#como-descobrir-o-que-um-módulo-oferece)
  - [Boas Práticas ao Trabalhar com Módulos](#boas-práticas-ao-trabalhar-com-módulos)
  - [Relação com os Exercícios 16 a 20](#relação-com-os-exercícios-16-a-20)
- [Aula 9 - Manipulando Texto + Exercícios 21 a 26](#aula-9---manipulando-texto--exercícios-21-a-26)
  - [O Conceito de String e o Gerenciamento na memória](#o-conceito-de-string-e-o-gerenciamento-na-memória)
  - [Técnica de Fatiamento de *String* (*Slicing*)](#técnica-de-fatiamento-de-string-slicing)
  - [Métodos de Análises de *Strings*](#métodos-de-análise-de-strings)
  - [Métodos de Transformação de *Strings*](#métodos-de-transformação-de-strings)
  - [Divisão e Junção de Textos](#divisão-e-junção-de-textos)
  - [Impressão de Textos Longos](#impressão-de-textos-longos)
  - [Relação com os Exercícios 21 a 26](#relação-com-os-exercícios-21-a-26)

---
## Aula 7 - Operadores Aritméticos + Formatação Avançada de `Print()` + Exercícios 5 a 15

> Vídeo de referência: [Curso Python #07 - Operadores Aritméticos](https://youtu.be/Vw6gLypRKmY)

### Introdução aos Operadores Aritméticos

Nesta aula, damos um passo importante: aprender a trabalhar com cálculos em Python. Diferente da matemática tradicional que usa símbolos como `÷` e `×`, a programação utiliza caracteres específicos do teclado para representar operações. Esses operadores são a base para qualquer tipo de processamento numérico e serão fundamentais para construir programas mais complexos.

#### Operadores Básicos

- **Adição:** `+` — soma dois valores.
  ```python
  print(5 + 3)      # 8
  print(10 + 20)    # 30
  print(2.5 + 1.5)  # 4.0
  ```

- **Subtração:** `-` — subtrai o segundo valor do primeiro.
  ```python
  print(10 - 3)     # 7
  print(5 - 8)      # -3
  print(7.5 - 2.5)  # 5.0
  ```

- **Multiplicação:** `*` (asterisco) — multiplica dois valores.
  ```python
  print(4 * 5)      # 20
  print(3 * 2.5)    # 7.5
  print(-2 * 3)     # -6
  ```

- **Divisão:** `/` (barra) — divide o primeiro valor pelo segundo, retornando sempre um número com casas decimais.
  ```python
  print(10 / 2)     # 5.0 (note o .0)
  print(7 / 2)      # 3.5
  print(9 / 3)      # 3.0
  ```

- **Exponenciação (Potência):** `**` (dois asteriscos juntos) — eleva um número a uma potência.
  ```python
  print(2 ** 3)     # 8 (2 elevado a 3)
  print(5 ** 2)     # 25 (5 elevado a 2)
  print(10 ** 0)    # 1 (qualquer número elevado a 0 é 1)
  ```

- **Divisão Inteira:** `//` (duas barras juntas) — realiza a divisão e descarta a parte decimal, retornando apenas o número inteiro.
  ```python
  print(10 // 3)    # 3 (não é 3.333...)
  print(7 // 2)     # 3 (não é 3.5)
  print(20 // 4)    # 5
  ```

- **Módulo (Resto da Divisão):** `%` (sinal de porcentagem) — retorna o resto de uma divisão inteira (não calcula porcentagem, mas sim o que sobra).
  ```python
  print(10 % 3)     # 1 (resto de 10 ÷ 3)
  print(7 % 2)      # 1 (resto de 7 ÷ 2)
  print(20 % 4)     # 0 (20 é divisível por 4)
  ```

#### Exemplo Prático de Divisão Inteira e Módulo

Considere o exemplo clássico: dividir 5 por 2. Ao armar essa conta, temos:

- Resultado inteiro: **2** (obtido via `5 // 2`).
- Resto da divisão: **1** (obtido via `5 % 2`).

Isso faz sentido pois $5 = 2 \times 2 + 1$, onde 2 é o quociente e 1 é o resto.

---
### Ordem de Precedência

Quando temos expressões matemáticas mais complexas, com múltiplos operadores, é essencial saber em qual ordem eles são executados. Do contrário, obteremos resultados incorretos. Por isso, o Python (assim como a matemática) segue uma ordem estrita e bem definida:

A regra mnemônica que muitos usam é *PEMDAS* (Parênteses, Exponenciação, Multiplicação/Divisão, Adição/Subtração), mas em Python a ordem é:

1. **`()` Parênteses:** Tudo o que estiver dentro deles é resolvido primeiro, tendo a prioridade **máxima**. Em Python, não se usam colchetes `[]` ou chaves `{}` para priorizar expressões matemáticas — esses símbolos têm outras funções na linguagem. Use sempre `()` para deixar clara sua intenção.

2. **`**` Potência:** É executada segundo, antes de qualquer multiplicação, divisão ou adição. A potência é uma operação muito poderosa e por isso recebe prioridade alta.

3. **`*`, `/`, `//`, `%` (nível intermediário):** Multiplicação, divisão, divisão inteira e resto têm **exatamente a mesma prioridade**. Se aparecerem juntos em uma expressão, são resolvidos **da esquerda para a direita**. Isso é importante para evitar erros sutis.

4. **`+`, `-` (nível mais baixo):** Adição e subtração são executadas por último e também têm a mesma prioridade entre si, sendo resolvidas **da esquerda para a direita**.

#### Exemplos Práticos de Precedência

**Exemplo 1: `5 + 3 * 2`**

```python
print(5 + 3 * 2)  # 11 (NÃO é 16)
```

Passo a passo:
- Primeiro: `3 * 2 = 6` (multiplicação tem prioridade)
- Depois: `5 + 6 = 11`

Se quiséssemos `(5 + 3) * 2`, seria necessário usar parênteses para obter `16`.

**Exemplo 2: `3 * 5 + 4 ** 2`**

```python
print(3 * 5 + 4 ** 2)  # 31
```

Passo a passo:
- Primeiro: `4 ** 2 = 16` (potência tem maior prioridade)
- Depois: `3 * 5 = 15` (multiplicação vem antes de adição)
- Por fim: `15 + 16 = 31`

**Exemplo 3: `3 * (5 + 4) ** 2`**

```python
print(3 * (5 + 4) ** 2)  # 243
```

Passo a passo:
- Primeiro: `(5 + 4) = 9` (parênteses têm prioridade máxima)
- Depois: `9 ** 2 = 81` (potência)
- Por fim: `3 * 81 = 243` (multiplicação)

**Exemplo 4: `10 / 2 * 3` — entendendo esquerda para direita**

```python
print(10 / 2 * 3)  # 15.0 (NÃO é 1.666...)
```

Passo a passo:
- Divisão e multiplicação têm mesma prioridade, então resolvemos **da esquerda para a direita**:
- `10 / 2 = 5.0`
- `5.0 * 3 = 15.0`

Se fosse `10 / (2 * 3)`, teríamos `10 / 6 = 1.666...`

---
### Operações com Strings e Recursos Especiais do Python

Além dos operadores tradicionais para números, o Python oferece recursos interessantes que facilitam a manipulação de dados numéricos e textuais. Esses recursos ampliam o que podemos fazer com operadores simples:

**Recursos Numéricos Especiais:**

- **Grandes números:** O Python gerencia automaticamente a memória para exibir números gigantescos (como $356^{522}$) sem estourar limites de variáveis — algo que outras linguagens não conseguem fazer tão facilmente.
- **Função `pow(base, expoente)`:** Uma alternativa ao operador `**` para cálculo de potência, útil em algumas situações.
- **Raízes utilizando frações:** Elevar um número a uma fração resulta em sua raiz. Por exemplo:
  - `81 ** (1/2)` resulta em `9.0` (raiz quadrada).
  - `8 ** (1/3)` resulta em `2.0` (raiz cúbica).

**Operadores com Strings (Texto):**

Interessantemente, alguns operadores funcionam diferente quando aplicados a texto. Não é adição e multiplicação no sentido matemático, mas operações de manipulação textual:

- O operador `+` funciona para **concatenar** (juntar) textos: `'Oi' + ' ' + 'Mundo'` resulta em `'Oi Mundo'`.
- O operador `*` funciona para **replicar** o texto: `'Oi' * 3` gera `'OiOiOi'`.

---
### Formatação Avançada de Saída (*Print*)

Tendo domínio nas diversas formas de calcular diferentes valores em Python, é hora de aprender a exibir esses resultados de diferentes maneiras. Nem sempre queremos simplesmente imprimir um número, às vezes precisamos alinhá-lo, limitar casas decimais ou criar uma saída visualmente interessante.

O método `.format()` é uma ferramenta poderosa para isso. Ele permite inserir valores dentro de uma *string* e formatar como desejamos:

Observe a chamada `texto.format(...)`: `.format()` é um **método** da string, por isso aparece depois do ponto e é chamado a partir do texto que contém os marcadores `{}`. Isso é diferente de uma função como `len(texto)`, chamada pelo nome e recebendo o texto como argumento.

#### Espaçamento e Alinhamento

**`{:20}` — Espaço fixo (padrão à esquerda):**

```python
print('|{:20}|'.format('Python'))
# |Python              |
```
O texto ocupa exatamente 20 caracteres, preenchendo os espaços em branco à direita.

**`{:>20}` — Alinhado à direita:**

```python
print('|{:>20}|'.format('Python'))
# |              Python|
```
Útil para alinhar números ou dados em colunas.

**`{:<20}` — Alinhado à esquerda:**

```python
print('|{:<20}|'.format('Python'))
# |Python              |
```
Alinhamento padrão em listas ou *labels*.

**`{:^20}` — Centralizado:**

```python
print('|{:^20}|'.format('Python'))
# |        Python      |
```
Perfeito para títulos e cabeçalhos.

**`{:=^20}` — Centralizado com preenchimento customizado:**

```python
print('{:=^20}'.format('Python'))
# =======Python======
```
Os espaços são preenchidos com o caractere `=`, criando uma linha decorativa. Você pode usar qualquer caractere aqui.

#### Formatação de Números

**`{:.3f}` — Limitar casas decimais:**

```python
valor = 3.14159
print('Pi = {:.3f}'.format(valor))
# Pi = 3.142
```
Útil para valores monetários, percentuais e outros números que não precisam de muitas casas decimais.

#### Manipulação de Linhas no *Print*

Além da formatação de conteúdo, podemos controlar como o `print()` quebra linhas:

- **`end=' '`**: Por padrão, `print()` termina com uma quebra de linha (`\n`). Usar `end=' '` substitui isso por um espaço, juntando vários *prints* na mesma linha:

```python
print('Olá', end=' ')
print('Mundo')
# Olá Mundo
```

- **`\n` — Quebra de linha dentro da *string:***

```python
print('Linha 1\nLinha 2')
# Linha 1
# Linha 2
```
Usa-se `\n` para inserir quebras de linha estratégicas no meio de um texto.

---
### Relação com os Exercícios 5 a 15

Para aprofundamento prático, consulte:

- <a href="./exe005.py">Exercício 5</a>
- <a href="./exe006.py">Exercício 6</a>
- <a href="./exe007.py">Exercício 7</a>
- <a href="./exe008.py">Exercício 8</a>
- <a href="./exe009.py">Exercício 9</a>
- <a href="./exe010.py">Exercício 10</a>
- <a href="./exe011.py">Exercício 11</a>
- <a href="./exe012.py">Exercício 12</a>
- <a href="./exe013.py">Exercício 13</a>
- <a href="./exe014.py">Exercício 14</a>
- <a href="./exe015.py">Exercício 15</a>

Os exercícios propostos nessa parte do curso ajudam a consolidar os conceitos abordados na aula, principalmente o uso de operadores aritméticos, a formatação de saída e a lógica básica de programação. Eles são uma excelente forma de praticar a escrita de código de maneira gradual e objetiva.

## Aula 8 - Utilizando Módulos + Exercícios 16 a 20 + Desafios

> Vídeo de referência: [Curso Python #08 - Utilizando Módulos](https://youtu.be/oOUyhGNib2Q)

### Introdução ao Uso de Módulos

Até este ponto, já vimos como escrever programas básicos com entradas, operações e saídas. Porém, em programação, é muito comum precisar de recursos que já foram implementados por outras pessoas, para não precisar reescrever tudo do zero. É exatamente nesse ponto que os módulos entram em cena. Um módulo é, em termos simples, um conjunto de funções, constantes e recursos prontos que podem ser reutilizados em nossos programas. Pense nele como uma biblioteca de ferramentas: em vez de construir cada instrumento do início, você pega aquilo que já está pronto e usa de forma prática.

Por padrão, a instalação básica do Python vem configurada com um conjunto enxuto de comandos e operadores de fábrica (como +, -, *, /, ). Essa arquitetura minimalista é intencional: serve para garantir que a linguagem permaneça leve, apresente inicialização rápida e não consuma memória RAM de forma desnecessária com recursos que o programador pode não precisar em scripts simples.

---
### Por Que Usar Módulos?

A instalação básica do Python já vem com um conjunto enxuto de recursos, o suficiente para começar a programar. Porém, para resolver problemas mais específicos, surgem necessidades maiores: cálculos matemáticos avançados, geração de números aleatórios, manipulação de texto, acesso a datas, interfaces gráficas, comunicação com internet e muito mais.

É nesse ponto que os módulos entram em cena. Eles expandem as funcionalidades do Python sem sobrecarregar a linguagem com tudo de uma vez. Assim, o programa permanece leve e eficiente, mas ganha acesso a ferramentas muito mais poderosas.

---
### Formas de Importação de Módulos

Existem duas formas fundamentais de importar recursos em Python, cada uma com um propósito diferente.

#### Importação Generalista: `import`

Essa abordagem traz todas as funcionalidades contidas em uma biblioteca para o ambiente do programa.

```python
import nome_da_biblioteca
```

Quando fazemos isso, o módulo inteiro passa a estar disponível. Para usar uma função específica, é necessário indicar o nome do módulo antes do recurso desejado.

```python
import math

print(math.sqrt(16))
```

Nesse exemplo, `sqrt()` é uma **função** disponibilizada pelo módulo `math`, por isso é preciso usar o prefixo `math.`. O ponto aqui indica em qual módulo a função está; não transforma `sqrt()` em método de um número.

#### Importação Específica: `from ... import ...`

Essa abordagem realiza uma importação mais direta, trazendo apenas a função ou o recurso que realmente será usado.

```python
from nome_da_biblioteca import funcao_especifica
```

Como a função foi puxada diretamente para o código, não é necessário usar o prefixo do módulo.

```python
from math import sqrt

print(sqrt(25))
```

Também é possível importar mais de uma função ao mesmo tempo:

```python
from nome_da_biblioteca import funcao_A, funcao_B
```

Essa forma é útil quando se deseja economizar escrita e trabalhar com apenas alguns recursos específicos.

---
### Módulos Nativos 

O Python, por natureza, é uma linguagem que valoriza a reutilização de código. Por isso, ele vem com uma grande quantidade de módulos prontos na sua biblioteca padrão.

#### Módulo `math`

A biblioteca `math` é um dos módulos nativos do Python voltado para operações matemáticas mais avançadas. Ele reúne funções e constantes que expandem o que já era possível fazer com os operadores aritméticos básicos.

Algumas das funções principais do módulo `math` são:

- `math.ceil()` — arredonda para cima.
- `math.floor()` — arredonda para baixo.
- `math.trunc()` — elimina as casas decimais, sem arredondar.
- `math.pow()` — calcula a potência.
- `math.sqrt()` — calcula a raiz quadrada.
- `math.factorial()` — calcula o fatorial de um número inteiro.

```python
import math

num = int(input('Digite um número: '))
raiz = math.sqrt(num)

print('A raiz de {} é igual a {}'.format(num, raiz))
print('Arredondada para cima: {}'.format(math.ceil(raiz)))
print('Arredondada para baixo: {}'.format(math.floor(raiz)))
```

Também é possível fazer uma importação específica, como no exemplo abaixo:

```python
from math import sqrt, floor

num = int(input('Digite um número: '))
raiz = sqrt(num)

print('A raiz de {} é {:.2f}'.format(num, floor(raiz)))
```

O módulo `math` também oferece funções de trigonometria, como seno, cosseno e tangente. Porém, é importante lembrar que o Python trabalha com ângulos em radianos.

```python
import math

angulo = 30
print(math.sin(math.radians(angulo)))
print(math.cos(math.radians(angulo)))
print(math.tan(math.radians(angulo)))
```

Esse detalhe é essencial para obter resultados corretos ao trabalhar com ângulos.

#### Módulo `random`

O módulo `random` é usado para gerar números aleatórios e fazer escolhas imprevisíveis. Esse recurso é muito utilizado em jogos, sorteios e simulações.

Funções básicas do módulo `random`:

- `random.random()` — gera um número real entre 0.0 e 1.0.
- `random.randint(inicio, fim)` — gera um inteiro aleatório dentro de um intervalo fechado.

```python
import random
num = random.random()
print(num)
```

```python
import random

numero_sorteado = random.randint(1, 10)
print(numero_sorteado)
```

Esses exemplos mostram como a aleatoriedade pode ser usada de forma simples e prática em programas.

---
### Módulos Externos e a Comunidade *PyPI*

Além dos módulos que já vêm com a instalação padrão do Python, existe uma grande comunidade de desenvolvedores que cria e compartilha bibliotecas externas. Esse ecossistema é conhecido como PyPI, que é o repositório oficial de pacotes Python.

O PyPI funciona como uma espécie de mercado de ferramentas para programadores. Nele, é possível encontrar bibliotecas para diferentes finalidades, como automação, inteligência artificial, análise de dados, desenvolvimento web, gráficos, jogos e muito mais.

Essas bibliotecas podem ser instaladas no ambiente do projeto com o comando `pip`, o que torna o Python ainda mais poderoso e flexível.

#### Módulo `emoji`

Um exemplo clássico de módulo externo é o `emoji`. Ele permite exibir emojis no terminal, tornando a saída do programa mais visual e interessante.

Para instalar esse módulo, normalmente usamos o comando `pip`:

```bash
pip install emoji
```

Depois da instalação, ele pode ser importado e usado assim:

```python
import emoji

print(emoji.emojize("Olá, Mundo :earth_americas:", use_aliases=True))
print(emoji.emojize("Python é fantástico :sunglasses:", use_aliases=True))
```

Esse exemplo mostra como módulos externos podem enriquecer a experiência do usuário e dar mais personalidade aos programas.

---
### Como Descobrir o que um Módulo Oferece

Uma habilidade muito importante nessa aula é saber explorar a documentação e os recursos dos módulos. Em vez de tentar memorizar tudo de cabeça, você pode recorrer a comandos que mostram o conteúdo disponível.

```python
import math

print(dir(math))
```

Esse comando lista tudo o que o módulo oferece. Já a função `help()` permite abrir a documentação de um recurso específico.

```python
import math

help(math.sqrt)
```

Essa prática é extremamente útil porque, em programação, é muito comum precisar consultar a documentação para saber exatamente como usar uma função.

---
### Boas Práticas ao Trabalhar com Módulos

Alguns cuidados importantes são necessários ao usar módulos:

- importe módulos no início do programa;
- prefira nomes claros e legíveis;
- use `import math` quando precisar de vários recursos do módulo;
- use `from math import sqrt` apenas quando for necessário importar algo específico;
- leia a documentação sempre que tiver dúvida sobre uma função;
- não tenha medo de testar exemplos pequenos antes de aplicá-los em programas maiores.

Essas boas práticas tornam o código mais compreensível e evitam problemas futuros.

---
### Relação com os Exercícios 16 a 20

Para aprofundamento prático consulte:

- <a href="./exe016.py">Exercício 16</a>
- <a href="./exe017.py">Exercício 17</a>
- <a href="./exe018.py">Exercício 18</a>
- <a href="./exe019.py">Exercício 19</a>
- <a href="./exe020.py">Exercício 20</a>

Esses exercícios são uma excelente oportunidade para colocar em prática tudo o que foi aprendido nesta aula, principalmente o uso de funções matemáticas, o cálculo de medidas como hipotenusa e razões trigonométricas, a aplicação de números aleatórios em situações simples e a utilização de recursos extras para melhorar a apresentação dos programas.

## Aula 9 - Manipulando Texto + Exercícios 21 a 26

> Vídeo de referência: [Curso Python #09 - Manipulando Texto](https://youtu.be/a7DH88vk2Sk)

### O Conceito de *String* e o Gerenciamento na Memória

Nesta aula, estudaremos um dos pilares da programação em Python: a manipulação de textos. A ideia central é compreender como as *strings* são organizadas na memória, como elas podem ser acessadas em partes específicas, como podem ser analisadas e transformadas e, por fim, como podem ser exibidas de forma mais elegante e organizada.

Também observaremos que as *strings* representam frases ou cadeias de caracteres delimitadas no Python por aspas simples ou aspas duplas (ex: `'Curso em Vídeo Python'`).

Quando atribuimos um valor textual a uma variável, o Python não armazena a frase inteira em um único bloco, mas sim em microespaços sequenciais na memória do computador, alocando cada letra, símbolo ou espaço em branco em uma posição específica.

- **Índices:** É possível observar que cada caractere recebe um número de identificação sequencial que começa obrigatoriamente no 0. Na frase `"Curso em Vídeo Python"`, os índices vão de `0` a `20`, totalizando 21 caracteres.

  ```python
  frase = 'Curso em Vídeo Python'
  print(frase[0])
  print(frase[6])
  ```

  Resultado esperado:
  ```python
  C
  e
  ```

- **Case-Sensitivity:** Observamos que o Python diferencia rigidamente letras maiúsculas de minúsculas. Um `"V"` maiúsculo e um `"v"` minúsculo são armazenados como entidades inteiramente distintas.

  ```python
  print('V' == 'v')
  ```

  Resultado esperado:
  ```python
  False
  ```

---
### Técnica de Fatiamento de *String* (*Slicing*)

Basicamente, fatiar uma *string* consiste em extrair pedaços específicos dela. Para realizar essa operação, usamos a estrutura de colchetes `[]` logo após o nome da variável. Os principais intervalos funcionam conforme as regras a seguir:

- **`frase[9]`**: Isola e retorna apenas o caractere localizado exatamente na posição 9.
- **`frase[9:13]`**: Define um início (9) e um fim (13). A regra fundamental do Python determina que o último valor do intervalo sempre é excluído da contagem. Portanto, esse comando captura as posições 9, 10, 11 e 12, deixando a posição 13 de fora.
- **`frase[9:21]`**: Observamos também que, embora o índice 21 não exista na frase (que vai até 20), o código funciona. Como o 21 é excluído, o interpretador captura o texto até a última posição real (20).
- **`frase[9:21:2]`**: O terceiro número, define o "passo" ou salto. Nesse caso, a coleta dos caracteres ocorre do índice 9 ao 20, pulando de dois em dois.
- **`frase[:5]`**: Ao omitir o primeiro valor antes dos dois pontos, o Python assume automaticamente o início da *string*, ou seja, o índice `0`.
- **`frase[15:]`**: Ao omitir o segundo valor, o fatiamento se inicia na posição indicada (15) e prossegue até o final do texto, independentemente do tamanho.
- **`frase[9::3]`**: Este comando permite combinar as regras anteriores. Ele começa no índice 9, segue até o final da *string* e avança de três em três caracteres.

  ```python
  frase = 'Curso em Vídeo Python'
  print(frase[9])
  print(frase[9:13])
  print(frase[9:21])
  print(frase[9:21:2])
  print(frase[:5])
  print(frase[15:])
  print(frase[9::3])
  ```

  Resultado esperado:
  ```python
  V
  Víde
  Vídeo Python
  VdoPto
  Curso
  Python
  VePh
  ```

---
### Métodos de Análise de *Strings*

Estas são funções e métodos que servem para investigar a estrutura do texto e extrair dados quantitativos ou lógicos:

Repare na forma de chamada: `len(frase)` é uma função que recebe a string como argumento; `frase.count('o')` e `frase.find('deo')` são métodos chamados a partir da própria string. A função ou método pode retornar um resultado para ser usado ou exibido.

- **`len(frase)`**: Função interna mede o comprimento do texto. Ela retorna um número inteiro correspondente ao total de caracteres e espaços que a *string* ocupa na memória.
- **`frase.count('o')`**: Método que conta a quantidade exata de vezes que o caractere minúsculo `'o'` surge no texto.
- **`frase.count('o', 0, 13)`**: Executa a contagem da letra `'o'` por meio de um fatiamento interno, restringindo a busca entre os índices 0 e 12.
- **`frase.find('deo')`**: Método que procura por uma sequência específica e aponta o índice exato onde essa *sub-string* se iniciou.
- **`frase.find('Android')`**: Observamos que, caso o método `find()` busque por uma palavra inexistente no texto, o Python retorna `-1` para indicar a ausência de correspondência.
- **`'Curso' in frase`**: O operador lógico `in` valida a existência de um termo dentro da *string*. O resultado gerado é um valor booleano: `True` ou `False`.

  ```python
  frase = 'Curso em Vídeo Python'
  print(len(frase))
  print(frase.count('o'))
  print(frase.count('o', 0, 13))
  print(frase.find('deo'))
  print(frase.find('Android'))
  print('Curso' in frase)
  ```

  Resultado esperado:
  ```python
  21
  2
  1
  6
  -1
  True
  ```

---
### Métodos de Transformação de *Strings*

Um conceito teórico também fundamental: as *strings* em Python são **imutáveis**. Elas não permitem alterar diretamente um único caractere de uma variável existente por meio de indexação direta (como fazer `frase[0] = 'J'`).

Observamos que os métodos de transformação não modificam a *string* original na memória; eles geram uma nova versão modificada.

Para que a alteração seja permanente na variável, é necessária uma reatribuição (ex: `frase = frase.upper()`).

- **`frase.replace('Python', 'Android')`**: Esse método substitui uma palavra ou sequência por outra dentro do texto de forma dinâmica.
- **`frase.upper()`**: Comando para converter todos os caracteres minúsculos em maiúsculos.
- **`frase.lower()`**: Realiza a operação inversa, convertendo as letras maiúsculas da *string* em minúsculas.
- **`frase.capitalize()`**: Reduz todas as letras para minúsculo e transforma estritamente o primeiro caractere da frase em maiúsculo.
- **`frase.title()`**: Realiza uma análise por palavra, identifica as quebras de palavras pelos espaços em branco e capitaliza a primeira letra de cada uma.

  ```python
  frase = 'Curso em Vídeo Python'
  print(frase.replace('Python', 'Android'))
  print(frase.upper())
  print(frase.lower())
  print(frase.capitalize())
  print(frase.title())
  ```

  Resultado esperado:
  ```python
  Curso em Vídeo Android
  CURSO EM VÍDEO PYTHON
  curso em vídeo python
  Curso em vídeo python
  Curso Em Vídeo Python
  ```

#### Remoção de Espaços Excedentes (Tratamento de Dados)

Como espaços em branco desnecessários, inseridos acidentalmente no início ou no fim de *strings*, podem ser higienizados com os seguintes métodos:

- **`frase.strip()`**: O método elimina todos os espaços em branco presentes nas extremidades do texto. Os espaços internos que separam as palavras são preservados.
- **`frase.rstrip()`**: Comando para remover apenas os espaços em branco localizados ao final do texto.
- **`frase.lstrip()`**: Remove apenas os espaços desnecessários localizados no começo do texto.

  ```python
  texto = '   Python   '
  print(texto.strip())
  print(texto.rstrip())
  print(texto.lstrip())
  ```

  Resultado esperado:
  ```python
  Python
  '   Python'
  'Python   '
  ```

---
### Divisão e Junção de Textos

Na sequência, formas de dividir e unir textos de maneira prática:

- **`frase.split()`**: Este é um método que divide o texto original, gerando uma estrutura de dados do tipo lista. Por padrão, os cortes ocorrem nos espaços em branco. Cada palavra isolada torna-se um elemento dessa lista e passa a contar com uma indexação interna própria.
- **`'-'.join(frase)`**:Este comando realiza o processo inverso da divisão. Ele agrupa os elementos de uma lista de palavras em uma nova *string* única, inserindo o caractere conector especificado entre eles.

  ```python
  frase = 'Curso em Vídeo Python'
  palavras = frase.split()
  print(palavras)
  print('-'.join(palavras))
  ```

  Resultado esperado:
  ```python
  ['Curso', 'em', 'Vídeo', 'Python']
  Curso-em-Vídeo-Python
  ```

---
### Impressão de Textos Longos

Por fim, uma maneira prática de exibir textos longos na tela, como menus ou instruções, mantendo as quebras de linha originais, sem o uso de múltiplos comandos `print()` linha por linha, é:

Iniciar o comando `print`, abrir três aspas seguidas `"""`, digitar todo o texto com suas respectivas quebras de linha e fechar com mais três aspas `"""`.

  ```python
  print("""
  Este é um texto
  com várias linhas
  e formatação preservada.
  """)
  ```

A formatação original é mantida integralmente na saída do terminal.

---
### Relação com os Exercícios 21 a 26

Para aprofundamento prático, verifique os exercícios a seguir:

- <a href="./exe021.py">Exercício 21</a>
- <a href="./exe022.py">Exercício 22</a>
- <a href="./exe023.py">Exercício 23</a>
- <a href="./exe024.py">Exercício 24</a>
- <a href="./exe025.py">Exercício 25</a>
- <a href="./exe026.py">Exercício 26</a>

Trabalhamos com exercícios que ajudam a consolidar o uso de índices, fatiamento, métodos de análise e transformação de textos. Eles permitem que os estudantes pratiquem a manipulação de *strings* de forma gradual e objetiva.

---
---

**Navegação:** <a href="../aula-04-a-06-mundo1/aula04a06_mundo1.md">← Aula anterior - Mundo 1 - Aula 4 a 6</a> | <a href="../aula-10-a-11-mundo1/aula10a11_mundo1.md">Próxima aula - Mundo 1 - Aula 10 a 11 →</a>