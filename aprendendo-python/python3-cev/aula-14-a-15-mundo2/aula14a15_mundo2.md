# Aula 14 a 15 do Curso Python 3 - Mundo 2

## Sumário

- [Aula 14 - Estruturas de Repetição (Parte 2) + Exercícios 57 a 65](#aula-14---estruturas-de-repetição-parte-2--exercícios-57-a-65)
  - [Introdução ao Laço `while`](#introdução-ao-laço-while)
  - [Teste Lógico e Variável de Controle](#teste-lógico-e-variável-de-controle)
  - [Sintaxe e Indentação](#sintaxe-e-indentação)
  - [Aplicações Práticas do `while`](#aplicações-práticas-do-while)
    - [Repetições com Limite Conhecido](#repetições-com-limite-conhecido)
    - [Condição de Parada (*Flag*)](#condição-de-parada-flag)
    - [Repetição Controlada pelo Usuário](#repetição-controlada-pelo-usuário)
    - [Combinando `while` com Condicionais](#combinando-while-com-condicionais)
  - [Comparação entre `for` e `while`](#comparação-entre-for-e-while)
  - [Relação com os Exercícios 57 a 65](#relação-com-os-exercícios-57-a-65)
- [Aula 15 - Interrompendo Repetições `while` + Exercícios 66 a 71](#aula-15---interrompendo-repetições-while--exercícios-66-a-71)
  - [Interrompendo um Laço com `break`](#interrompendo-um-laço-com-break)
  - [Laços Infinitos com `while True`](#laços-infinitos-com-while-true)
  - [F-strings: Formatação de Strings](#f-strings-formatação-de-strings)
  - [Relação com os Exercícios 66 a 71](#relação-com-os-exercícios-66-a-71)

---
## Aula 14 - Estruturas de Repetição (Parte 2) + Exercícios 57 a 65

> Vídeo de referência: [Curso Python #014 - Estrutura de repetição while](https://youtu.be/LH6OIn2lBaI)

### Introdução ao Laço `while`

Na aula anterior, estudamos o laço `for`, indicado principalmente para situações em que o número de repetições ou o intervalo já é conhecido. Nesta aula, continuaremos o estudo das estruturas de repetição com o `while`, que executa um bloco de código enquanto uma condição lógica for verdadeira.

O `while` é especialmente útil quando não sabemos antecipadamente quantas vezes será necessário repetir uma ação. O laço pode, por exemplo, continuar até que o usuário informe um valor específico ou decida encerrar a execução.

---
### Teste Lógico e Variável de Controle

As estruturas `for` e `while` controlam a repetição de maneiras diferentes:

- **`for` (variável de controle):** percorre uma sequência ou intervalo, como `range(1, 10)`.
- **`while` (teste lógico):** verifica uma condição antes de cada repetição. O bloco é executado enquanto o resultado for verdadeiro.

Como o `while` depende de uma condição, é importante garantir que alguma ação dentro do laço possa eventualmente torná-la falsa. Caso contrário, o programa continuará repetindo indefinidamente.

---
### Sintaxe e Indentação

A palavra reservada `while` é seguida por uma condição lógica e dois-pontos (`:`). As instruções indentadas abaixo dela pertencem ao laço; as instruções alinhadas com `while` são executadas depois que a condição se torna falsa.

```Python
while not chegou_na_maca:
    dar_passo()

pegar_maca()
```

Nesse exemplo, `dar_passo()` é executado enquanto `chegou_na_maca` for falso. Quando a condição mudar, o programa sai do laço e executa `pegar_maca()`.

---
### Aplicações Práticas do `while`

---
#### Repetições com Limite Conhecido

Embora o `for` seja normalmente mais direto para intervalos conhecidos, também é possível fazer uma contagem com `while`. Nesse caso, inicializamos a variável de controle antes do laço e atualizamos seu valor dentro dele:

```Python
# Contagem de 1 até 9
c = 1
while c < 10:
    print('Contador atual: {}'.format(c))
    c += 1

print('Fim da contagem.')
```

O incremento `c += 1` é essencial: sem ele, `c` permaneceria igual a `1` e a condição `c < 10` continuaria verdadeira.

---
#### Condição de Parada (*Flag*)

Um *flag* é um valor usado para indicar que a repetição deve terminar. No exemplo abaixo, o programa continua lendo números até que o usuário digite `0`:

```Python
n = 1
while n != 0:
    n = int(input('Digite um valor (0 para parar): '))

print('Programa encerrado.')
```

A variável `n` começa com um valor diferente de `0` para que o laço seja iniciado e a primeira entrada seja solicitada. Quando o usuário digita `0`, a condição se torna falsa e o laço termina.

---
#### Repetição Controlada pelo Usuário

Também podemos perguntar ao usuário, ao final de cada repetição, se ele deseja continuar:

```Python
resposta = 'S'
while resposta == 'S':
    valor = int(input('Digite um valor: '))
    resposta = input('Deseja continuar? [S/N] ').strip().upper()

print('Execução finalizada.')
```

O método `.strip()` remove espaços antes e depois da resposta, e `.upper()` converte as letras para maiúsculas. Assim, tanto `s` quanto `S` permitem continuar.

---
#### Combinando `while` com Condicionais

Podemos usar estruturas condicionais dentro de um laço para decidir como processar cada valor. Neste exemplo, contamos números pares e ímpares até que `0` seja digitado. O valor de parada não entra na contagem:

```Python
n = 1
par = impar = 0

while n != 0:
    n = int(input('Digite um valor (0 para parar): '))

    if n != 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1

print('Você digitou {} números pares e {} números ímpares!'.format(par, impar))
```

O primeiro `if` verifica se o número é diferente do *flag*. Somente então o programa testa se ele é par ou ímpar.

---
### Comparação entre `for` e `while`

| Critério | `for` | `while` |
|---|---|---|
| Controle da repetição | Percorre uma sequência ou intervalo | Repete enquanto uma condição for verdadeira |
| Uso comum | Quantidade ou intervalo de repetições conhecido | Repetições que dependem de uma condição ou interação |
| Atualização do controle | Geralmente realizada pelo próprio laço | Deve ser considerada na lógica do programa |
| Atenção principal | Definir corretamente a sequência | Garantir uma condição de parada |

As duas estruturas podem resolver alguns dos mesmos problemas. A escolha depende de qual delas deixa mais clara a lógica da tarefa.

---
### Relação com os Exercícios 57 a 65

Os exercícios a seguir colocam em prática o uso do `while` em situações variadas, como validação de dados, repetição controlada pelo usuário, contadores, acumuladores e condições de parada. Ao resolvê-los, observe como a condição do laço determina quando cada programa deve continuar ou encerrar.

- <a href="./exe057.py">Exercício 57 - Validação de Dados</a>
- <a href="./exe058.py">Exercício 58 - Jogo da Adivinhação v2.0</a>
- <a href="./exe059.py">Exercício 59 - Menu de Opções</a>
- <a href="./exe060.py">Exercício 60 - Cálculo do Fatorial</a>
- <a href="./exe061.py">Exercício 61 - Progressão Aritmética v2.0</a>
- <a href="./exe062.py">Exercício 62 - Super Progressão Aritmética v3.0</a>
- <a href="./exe063.py">Exercício 63 - Sequência de Fibonacci v1.0</a>
- <a href="./exe064.py">Exercício 64 - Tratando Vários Valores v1.0</a>
- <a href="./exe065.py">Exercício 65 - Maior e Menor Valores</a>

---
## Aula 15 - Interrompendo Repetições `while` + Exercícios 66 a 71

> Vídeo de referência: [Curso Python #15 - Interrompendo repetições while](https://youtu.be/1OFp_-R2B2A)

Nesta aula, o foco é aprender a interromper uma repetição quando uma condição de saída for atingida, mesmo quando não sabemos antecipadamente quantas vezes o laço precisará executar. Também é apresentada a sintaxe de *f-strings*, uma forma prática de inserir valores e expressões dentro de textos.

---
### Interrompendo um Laço com `break`

Em alguns problemas, não há um número fixo de repetições. O programa continua trabalhando até que uma situação específica aconteça. A instrução `break` encerra imediatamente o laço em que está e transfere a execução para a primeira linha depois dele.

```Python
contador = 0

while True:
    numero = int(input('Digite um número (0 para encerrar): '))

    if numero == 0:
        break

    contador += 1

print('Foram informados {} números.'.format(contador))
```

Quando o usuário digita `0`, o `break` termina a repetição. Como a verificação acontece antes do incremento, o valor usado para encerrar não é contabilizado.

---
### Laços Infinitos com `while True`

Uma condição constante como `True` faz com que o `while` continue repetindo. Esse padrão é conhecido como laço infinito e pode ser útil quando a condição de saída é avaliada dentro do bloco, junto com as ações que o programa executa.

O uso de `while True` deve vir acompanhado de uma saída, normalmente por meio de `break`. Sem essa condição, o programa continuará executando o laço:

```Python
soma = 0
quantidade = 0

while True:
    valor = int(input('Digite um valor (999 para encerrar): '))

    if valor == 999:
        break

    soma += valor
    quantidade += 1

print(f'Você digitou {quantidade} valores e a soma foi {soma}.')
```

O número `999` funciona como condição de parada e não é adicionado à soma nem à quantidade. A posição do `break` é importante: primeiro verificamos se o valor encerra o programa e só depois processamos os demais valores.

---
### F-strings: Formatação de Strings

As *f-strings* permitem inserir variáveis e expressões diretamente em uma string. Para utilizá-las, coloque a letra `f` antes das aspas e escreva, entre chaves (`{}`), o valor que deseja exibir:

```Python
nome = 'Ana'
idade = 20

print(f'{nome} tem {idade} anos.')
print(f'Daqui a um ano, terá {idade + 1} anos.')
```

Também é possível controlar a apresentação de números. Por exemplo, `:.2f` formata um valor real com duas casas decimais:

```Python
preco = 19.9
print(f'Preço: R$ {preco:.2f}')
```

F-strings são uma alternativa concisa ao método `.format()` e facilitam a leitura quando uma mensagem combina texto com valores calculados.

---
### Relação com os Exercícios 66 a 71

Os exercícios desta aula permitem praticar repetições cujo encerramento depende dos dados ou de uma condição encontrada durante a execução. Use `break` com atenção para encerrar o laço no momento correto e evite processar o valor que serve apenas como condição de parada. As f-strings também podem ser usadas para apresentar resultados de forma clara.

- <a href="./exe066.py">Exercício 66</a>
- <a href="./exe067.py">Exercício 67</a>
- <a href="./exe068.py">Exercício 68</a>
- <a href="./exe069.py">Exercício 69</a>
- <a href="./exe070.py">Exercício 70</a>
- <a href="./exe071.py">Exercício 71</a>

---
---

**Navegação:** <a href="../aula-12-a-13-mundo2/aula12a13_mundo2.md">← Aula anterior - Mundo 2 - Aula 12 a 13</a> | <a href="../aula-16-a-17-mundo3/aula16a17_mundo3.md">Próxima aula - Mundo 3 - Aula 16 a 17 →</a>