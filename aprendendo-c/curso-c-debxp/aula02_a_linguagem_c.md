# Aula 2 - A Linguagem C

**Navegação:** [Índice do curso](README.md) · [← Aula anterior](aula01_o_que_e_um_programa_de_computador.md) · Próxima aula: não disponível

## Sumário

- [Apresentando a Linguagem C](#apresentando-a-linguagem-c)
- [Origens da Linguagem C](#origens-da-linguagem-c)
  - [O Projeto UNIX](#o-projeto-unix)
  - [Dennis Ritchie e Ken Thompson](#dennis-ritchie-e-ken-thompson)
  - [BCPL, B e C](#bcpl-b-e-c)
- [Evolução e Padronização](#evolução-e-padronização)
- [Características da Linguagem C](#características-da-linguagem-c)
- [Conclusão](#conclusão)

---

Vídeo da aula: [LINGUAGEM C - Aula 2 - A Linguagem C](https://youtu.be/LGP5TNp90tQ)

Nesta aula será apresentada a linguagem C a partir de sua história e da necessidade que levou à sua criação. Entender o contexto ajuda a compreender suas características, seus pontos fortes e até algumas de suas decisões incomuns.

## Apresentando a Linguagem C

A linguagem C é amplamente utilizada em várias áreas da programação, especialmente no desenvolvimento de:

- Sistemas operacionais;
- Compiladores;
- Interpretadores;
- Sistemas embarcados;
- Drivers;
- Software de infraestrutura;
- Aplicações que exigem alto controle sobre memória e hardware.

Embora seja fácil encontrar classificações prontas, C faz mais sentido quando estudada como resultado de uma série de problemas técnicos enfrentados na história da computação.

## Origens da Linguagem C

### O Projeto UNIX

C surgiu no contexto do desenvolvimento do sistema operacional UNIX, no início da década de 1970, no Bell Labs. Naquela época, parte dos sistemas precisava ser escrita em linguagem de baixo nível, como linguagem de montagem.

O UNIX já havia sido desenvolvido em uma combinação de linguagem de montagem e ferramentas próprias. A busca por uma linguagem que permitisse reescrever e manter o sistema de forma mais organizada foi um dos principais fatores que levou ao surgimento de C.

O projeto mostrou que uma linguagem de programação podia ser usada não apenas para pequenos programas, mas também para construir sistemas complexos.

### Dennis Ritchie e Ken Thompson

As principais figuras ligadas à criação de C foram:

- **Dennis Ritchie**: desenvolveu C a partir da evolução da linguagem B e participou da consolidação da linguagem e do UNIX;
- **Ken Thompson**: participou da criação do UNIX e desenvolveu a linguagem B, baseada em parte em BCPL.

Ken Thompson criou B para trabalhar com o computador PDP-7. Posteriormente, o projeto passou a utilizar também o PDP-11, cuja organização de memória era diferente e exigia recursos que B não oferecia adequadamente.

### BCPL, B e C

A linguagem C não surgiu isoladamente. Ela pertence a uma evolução de linguagens:

- **BCPL**: linguagem criada por Martin Richards, da qual B herdou parte da sintaxe e da semântica;
- **Linguagem B**: criada por Ken Thompson como uma simplificação ligada às necessidades do projeto UNIX;
- **Linguagem C**: criada por Dennis Ritchie em 1972, a partir da evolução da linguagem B no PDP-11.

No início, a nova linguagem chegou a ser chamada de **NB**, mas o nome foi trocado para C.

A linguagem B era implementada por um interpretador e não possuía tipos de dados suficientes para representar diferentes formas de organização da memória. Como C precisava ser usada para escrever sistemas reais no PDP-11, Dennis Ritchie ampliou a linguagem e introduziu tipos mais adequados.

Em 1973, C recebeu tipos agregados, conhecidos atualmente como **structs**. Com esse recurso, ficou possível reescrever grande parte do UNIX em C e transformar C em uma linguagem central para o desenvolvimento do sistema.

## Evolução e Padronização

Por ser usada por muitas pessoas e arquiteturas diferentes, C precisou de especificações formais que definissem seu comportamento.

Os principais marcos de padronização são:

- **C89**: padronização publicada pela ANSI em 1989;
- **C90**: ratificação pela ISO em 1990;
- **C99**: nova revisão publicada em 1999;
- **C11**: revisão publicada em 2011;
- **C17/C18**: revisão voltada principalmente à correção e manutenção da especificação C11;
- **C23**: revisão publicada oficialmente em 2024 pela ISO/IEC 9899.

O objetivo dessas especificações é tornar a linguagem previsível entre compiladores e plataformas, ainda permitindo implementações específicas quando necessário.

## Características da Linguagem C

Com base no contexto apresentado na aula, C pode ser classificada da seguinte forma:

### Linguagem de Alto Nível

C é uma linguagem de alto nível em relação à linguagem de máquina. Ela não exige que o programador escreva diretamente os binários do processador, mas continua permitindo forte controle sobre:

- Memória;
- Endereços;
- Tipos de dados;
- Recursos de hardware.

### Linguagem de Terceira Geração

Por combinar alto nível de abstração e propósito geral, C pode ser considerada uma linguagem de terceira geração.

### Linguagem de Propósito Geral

C pode ser aplicada em diferentes tipos de problema. Ela não foi criada para um único domínio específico.

### Linguagem Imperativa e Procedural

C é uma linguagem imperativa porque descreve as ações que o computador deve executar passo a passo.

Ela também é procedural porque organiza essas ações em procedimentos conhecidos como **funções**.

### Linguagem Estruturada

C permite organizar o código em funções e utilizar estruturas de controle como:

- Condicionais;
- Repetições;
- Agrupamentos de instruções.

### Linguagem Compilada

O código fonte escrito em C normalmente passa por um compilador antes da execução. Portanto, C utiliza um modelo de execução por compilação.

Exemplos de compiladores incluem GCC e Clang.

## Conclusão

A linguagem C nasceu da necessidade de reescrever e manter o UNIX com mais portabilidade e organização do que a linguagem de montagem permitia.

Sua evolução começou com BCPL, passou pela linguagem B e chegou a C com Dennis Ritchie e Ken Thompson no Bell Labs. O suporte a tipos agregados, como os `structs`, permitiu a reescrita do UNIX em C e consolidou o uso da linguagem em sistemas complexos.

C é uma linguagem:

- De alto nível;
- De propósito geral;
- De terceira geração;
- Imperativa;
- Procedural;
- Estruturada;
- Implementada por compiladores.

---

**Navegação:** [← Aula anterior](aula01_o_que_e_um_programa_de_computador.md) · [Índice do curso](README.md) · Próxima aula: não disponível