# Aula 1 - O que é um Programa de Computador

**Navegação:** [Índice do curso](README.md) · Aula anterior: nenhuma · [Próxima aula](aula02_a_linguagem_c.md)

## Sumário

- [O que é um Programa de Computador](#o-que-é-um-programa-de-computador)
  - [Instruções que Descrevem Passos](#instruções-que-descrevem-passos)
  - [Uma Tarefa Realizável pelo Computador](#uma-tarefa-realizável-pelo-computador)
  - [Uma Linguagem que o Computador Entende](#uma-linguagem-que-o-computador-entende)
- [Código Fonte e Código de Máquina](#código-fonte-e-código-de-máquina)
- [Da Linguagem de Máquina às Linguagens de Alto Nível](#da-linguagem-de-máquina-às-linguagens-de-alto-nível)
- [Como o Código é Traduzido](#como-o-código-é-traduzido)
- [C no Contexto das Linguagens de Programação](#c-no-contexto-das-linguagens-de-programação)
- [Conclusão](#conclusão)

---

Vídeo da aula: [LINGUAGEM C - Aula 1 - O que é um programa de computador](https://youtu.be/Ft-5CBaxtxk)

Nesta aula será apresentada a ideia fundamental por trás da programação: um programa é formado por instruções escritas para que um computador execute uma tarefa.

## O que é um Programa de Computador

Uma definição comum para programa de computador é:

> Um conjunto de instruções que descrevem os passos que o computador deve executar para realizar uma tarefa.

Essa definição pode ser analisada em três partes:

1. O programa contém instruções que descrevem passos;
2. Esses passos representam uma tarefa que pode ser realizada;
3. Os passos precisam ser escritos em uma linguagem compreendida pelo computador.

### Instruções que Descrevem Passos

Um programa é um conjunto organizado de instruções. Assim como uma receita de bolo ou um roteiro, ele descreve o que deve ser feito e a ordem em que as ações devem ocorrer.

Por exemplo, um programa pode conter instruções para:

- Exibir uma mensagem;
- Ler dados fornecidos pelo usuário;
- Realizar um cálculo;
- Salvar ou modificar informações;
- Tomar uma decisão e executar caminhos diferentes.

Um código escrito em C, por exemplo, pode conter instruções para o computador imprimir uma mensagem no terminal.

### Uma Tarefa Realizável pelo Computador

As instruções precisam representar uma tarefa possível de ser executada pelo computador. Não basta apenas escrever os passos em algum formato: esses passos precisam corresponder a operações que a máquina consegue realizar.

O computador é capaz de executar tarefas como processar números, manipular dados armazenados na memória e controlar dispositivos. Por isso, uma instrução para exibir texto no terminal é realizável.

### Uma Linguagem que o Computador Entende

Há uma diferença importante entre entender a tarefa como seres humanos e escrever instruções na forma que o computador entende.

As pessoas conseguem ler linguagens de programação como C, mas o processador não executa diretamente todo código escrito em C. Ele precisa receber instruções na linguagem da máquina.

## Código Fonte e Código de Máquina

O texto escrito pelo programador em C, Python, Java ou outra linguagem é chamado de **código fonte**.

O código fonte utiliza elementos de uma linguagem de programação:

- Sintaxe;
- Palavras reservadas;
- Estruturas;
- Operadores;
- Regras semânticas.

Já o **código de máquina** é composto por instruções binárias que o processador consegue reconhecer e executar. Esses valores são representados por sinais elétricos associados aos dígitos `0` e `1`.

As instruções do processador possuem códigos de operação, conhecidos como *opcodes*. Cada arquitetura pode reconhecer seus próprios códigos de operação.

Quando um programa é carregado na memória, a CPU pode buscar uma instrução, decodificá-la, processá-la e continuar para a próxima instrução do programa.

## Da Linguagem de Máquina às Linguagens de Alto Nível

Programar diretamente com códigos binários seria extremamente difícil. Por isso, surgiram diferentes formas de representar instruções:

- **Código de máquina**: instruções binárias executáveis diretamente pelo processador;
- **Linguagem de montagem (*assembly*)**: representação textual dos códigos de operação e endereços, mais legível que os valores binários;
- **Linguagens de alto nível**: linguagens com maior abstração para que os programadores possam escrever instruções de forma mais compreensível.

C é uma linguagem de alto nível e faz parte das linguagens de terceira geração. Ela continua próxima dos conceitos da máquina, mas permite expressar um programa com maior clareza do que escrever diretamente em código de máquina.

## Como o Código é Traduzido

O código fonte precisa ser convertido para uma forma compreendida pelo computador. Essa tradução é responsabilidade de uma implementação da linguagem.

As principais formas são:

- **Montadores (*assemblers*)**: transformam código escrito em linguagem de montagem em código de máquina;
- **Compiladores**: traduzem um código fonte escrito em linguagem de alto nível para código de máquina ou para outro formato executável;
- **Interpretadores**: leem e executam o programa, geralmente processando o código linha por linha ou em unidades menores.

No caso da linguagem C, o código normalmente é compilado. Exemplos de compiladores são o GCC (*GNU Compiler Collection*) e o Clang.

No caso de uma linguagem interpretada como Python, o interpretador lê as linhas do programa e executa as ações correspondentes.

Mesmo nesses casos, a execução final depende de instruções que o processador seja capaz de interpretar.

## C no Contexto das Linguagens de Programação

Com os conceitos estudados nesta aula, podemos classificar C da seguinte forma:

- É uma **linguagem de alto nível**;
- É considerada uma linguagem de **terceira geração**;
- Geralmente utiliza **compiladores** para transformar o código fonte em um programa executável.

Essa distância em relação à linguagem de máquina permite que o programador se concentre na lógica do problema, enquanto o compilador cuida da tradução necessária para o computador executar o programa.

## Conclusão

Um programa de computador é o conjunto de instruções que informa ao computador como realizar uma tarefa.

Para que isso funcione, o programa precisa:

- Estar escrito de forma organizada;
- Representar uma tarefa que o computador possa executar;
- Ser convertido para uma linguagem que o processador entenda;
- Ser armazenado e executado pela máquina.

A linguagem C oferece uma forma de escrever esse código fonte com abstrações mais próximas da lógica humana. Nas próximas aulas, veremos os compiladores e o ambiente necessários para criar e executar os primeiros programas em C.

---

**Navegação:** [← Índice do curso](README.md) · [Próxima aula →](aula02_a_linguagem_c.md)