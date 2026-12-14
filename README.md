# Avaliação P3

## Identificação
**Instituição:** Universidade federal do Maranhão

**Curso:** Bacharel interdisciplinar em ciência e tecnologia

**Alunos:** Anderson Diego Araujo de Freitas, Antonio Igor Campelo Mendes, Iago Gabriel Machado Rodrigues, Joel Cristhian Messias de Menezes, Samuel Pinheiro dos Santos, Sostenes Santos e Santos

# Planejador de Estudos

Desafio Computacional: Da ideia à solução. 

Área: **Educação**.

## Etapa 1: Compreensão do problema

**Problema.** Estudantes acumulam provas e trabalhos de várias disciplinas e têm dificuldade de decidir o que estudar primeiro. Com isso, podem perder prazos ou deixar o mais importante para a última hora.

**Beneficiados.** Estudantes do ensino superior, técnico e médio, em especial quem concilia estudo e trabalho.

**Contribuição da computação.** O programa guarda as atividades, calcula a prioridade de cada uma com o mesmo critério e monta um plano para as horas disponíveis no dia. Desse modo, a computação auxilia os alunos a obterem êxito na sua jornada acadêmica, organizando de forma ágil tendo como referência a matriz de GUT que ajuda a decidir qual problema ou tarefa resolver primeiro ao definir seus critérios.

## Etapa 2: Pensamento computacional

**Decomposição**
1. Cadastrar uma atividade.
2. Salvar e carregar os dados.
3. Calcular os dias restantes e a prioridade.
4. Ordenar as atividades pendentes.
5. Distribuir as horas do dia.
6. Marcar atividades concluídas.

**Reconhecimento de padrões.** Toda atividade, de qualquer disciplina, tem prazo, importância e esforço estimado. Quanto menor o prazo e maior o peso ou o esforço, mais urgente ela é.

**Abstração.** Usamos só disciplina, descrição, prazo, importância, horas e situação. Ficam de fora professor, sala, nota obtida e horário da entrega.

**Estratégia.** Atividades atrasadas vêm primeiro. Dentro de cada grupo (atrasadas e no prazo), a ordem segue a pontuação:

    prioridade = importância × horas necessárias ÷ dias disponíveis (contando hoje)

O plano do dia percorre a lista nessa ordem até acabarem as horas livres (algoritmo guloso).

Exemplo: uma prova com importância 5 e 6 h, daqui a 2 dias (3 dias disponíveis), tem prioridade 5 × 6 ÷ 3 = 10. Um trabalho com importância 3 e 4 h, daqui a 7 dias, tem 3 × 4 ÷ 8 = 1,5. A prova vem antes.

## Etapa 3: Representação da solução

### Fluxograma 1: menu principal

Depois de cada ação (1 a 4), o programa volta ao menu.

```mermaid
flowchart TD
    A([Início]) --> B[Carregar tarefas salvas]
    B --> C{"Menu: qual opção?"}
    C -->|1| D["Cadastrar tarefa"]
    C -->|2| E["Ver tarefas por prioridade"]
    C -->|3| F["Gerar plano de hoje"]
    C -->|4| G["Concluir tarefa"]
    C -->|0| H([Fim])
```

### Fluxograma 2: gerar plano de hoje (opção 3)

```mermaid
flowchart TD
    A[/Informar horas livres/] --> B[Ordenar tarefas pendentes]
    B --> C{"Há horas livres e<br>tarefas na lista?"}
    C -->|Sim| D["Pôr a próxima tarefa<br>no plano e descontar<br>as horas"]
    D --> C
    C -->|Não| E[/Mostrar o plano/]
    E --> F([Voltar ao menu])
```

### Pseudocódigo do plano de estudos

```
LER horas_livres
pendentes <- tarefas não concluídas
ORDENAR pendentes: atrasadas primeiro, depois maior prioridade
PARA CADA tarefa EM pendentes
    SE horas_livres <= 0 ENTÃO PARAR
    horas <- MENOR(tarefa.horas, horas_livres)
    ADICIONAR (tarefa, horas) AO plano
    horas_livres <- horas_livres - horas
FIM PARA
ESCREVER plano
```

### Entradas, processamento e saídas

| Entradas | Processamento | Saídas |
|---|---|---|
| Disciplina, atividade, prazo, importância, horas, horas livres no dia, opção do menu | Validação, cálculo de dias e prioridade, ordenação, distribuição das horas | Lista priorizada, situação de cada prazo, plano do dia |

### Representação dos dados

Cada atividade é um dicionário; o conjunto é uma lista, salva em `tarefas.json`.

| Campo | Tipo | Exemplo |
|---|---|---|
| disciplina | texto | "Algoritmos" |
| descricao | texto | "Prova sobre laços" |
| prazo | texto (AAAA-MM-DD) | "2026-12-18" |
| peso (importância) | inteiro de 1 a 5 | 5 |
| horas | real | 6.0 |
| concluida | lógico | false |

## Etapa 4: Implementação

Código em [`planejador_estudos.py`](planejador_estudos.py). Requer Python 3.7 ou superior e não usa bibliotecas externas.

```bash
python planejador_estudos.py
```

| Fundamento | Onde aparece no código |
|---|---|
| Entrada e saída | `input` e `print` |
| Variáveis e tipos | texto, inteiro, real, lógico e data |
| Condicionais | `situacao`, menu |
| Repetição | laço do menu, validações, `montar_plano` |
| Funções | uma função para cada parte da decomposição |
| Listas e dicionários | conjunto de atividades e cada atividade |
| Ordenação | `sorted` em `ordenar_pendentes` |
| Arquivos | leitura e escrita em JSON |
| Tratamento de erros | `try` / `except` |

**Limitações.** O programa não registra estudo parcial: as horas de uma atividade só saem da lista quando ela é concluída. A fórmula de prioridade é um critério simples, definido para este protótipo. A interface é apenas de terminal.

**Melhorias possíveis.** Registrar horas estudadas, criar interface gráfica e enviar lembretes.

## Etapa 5: Reflexão crítica

**Anderson diego araujo de freitas:**
<p align="justify"> comecei achando que programar era só decorar comando, logo vi que antes vem o pensar, decompor um problema, reconhecer padrões, abstrair o que não importa e montar um algoritmo, mudou o jeito como encaro qualquer tarefa.
Depois a gente colocou isso em prática com a lógica de programação e a dinâmica de programar a “máquina de misto”, ali caiu a ficha: o computador faz exatamente o que mandamos, não o que a gente quis dizer. O Pseudocódigo e fluxograma me ajudaram a organizar a ideia antes de escrever o código.
No Python, passamos por variáveis, tipos, operadores, if, elif, else e match case, e depois listas e dicionários, também entendi que fazer funcionar é só o começo, precisamos refatorar, seguir boas práticas e versionar o código para evitar dor de cabeça.
Do outro lado, vi o que acontece “por baixo do capô”: arquitetura de Von Neumann, CPU, ciclo de busca, memórias, barramentos, entrada e saída, aprendi também conversão de bases, tabela ASCII e tipos de software. Por fim, métodos ágeis, ciclo de vida do software, paradigmas e mercado me mostraram que desenvolver um sistema é bem mais que digitar código.
Minha maior dificuldade foi a conversão de bases, no começo binário, octal, decimal e hexadecimal pareciam quatro idiomas diferentes. Eu errava a ordem dos restos, me perdia nas potências e esquecia que, no hexadecimal, o A vale 10, só melhorou quando parei de decorar e entendi que a lógica é a mesma: cada posição vale uma potência da base. Fazer a calculadora de bases no laboratório ajudou muito, porque para ensinar o computador eu precisei entender de verdade.
onde irei utilizar os conteúdos:
O Pensamento computacional pode ser usado: Para quebrar qualquer problema grande, na faculdade, no trabalho ou em casa;
Algoritmos, pseudocódigo e fluxograma: Para planejar um programa ou explicar um processo antes de executar;
Variáveis, tipos e operadores: Em cálculos e cadastros, como média de notas ou controle de gastos;
Condicionais (if, match case): Em decisões como aprovar ou reprovar, menus, validação de senha;
Listas, dicionários e CRUD: Em agendas, estoques e cadastro de alunos ou clientes;
Boas práticas, refatoração e versionamento: Em projetos em grupo e no GitHub, sem perder o que já funcionava;
Hardware e arquitetura: Para escolher ou diagnosticar um computador e entender por que um programa fica lento;
Conversão de bases e ASCII: Em redes, cores no design, memória e codificação de texto;
Tipos de software: Para escolher a ferramenta certa e entender licenças;
Métodos ágeis e ciclo de vida: Para organizar um projeto: levantar, desenvolver, testar, entregar e manter;
Paradigmas e mercado: Para escolher linguagens e a área em que quero atuar.
No fim, saio diferente de como entrei, ainda travo em alguns exercícios, mas agora sei por onde começar: respiro, divido o problema em partes e testo uma etapa de cada vez. </p>


**Samuel Pinheiro dos Santos:**
<p align="justify"> Durante a disciplina de Fundamentos da Computação, aprendi que programar não é simplesmente escrever códigos, mas entender um problema e pensar na melhor forma de resolvê-lo. Os conteúdos de pensamento computacional, pseudocódigo e fluxogramas me ajudaram a entender melhor como organizar minhas ideias antes de começar a programar.
Nas aulas práticas de Python, aprendi a trabalhar com variáveis, condicionais, listas e dicionários. Também consegui entender melhor a importância de organizar o código e utilizar ferramentas como o GitHub para desenvolver trabalhos em equipe.
Além da programação, pude aprender mais sobre o funcionamento dos computadores, seus componentes, a diferença entre hardware e software e como funcionam as conversões entre bases numéricas.
Com o desenvolvimento do Planejador de Estudos, consegui perceber como os conteúdos estudados durante o semestre podem ser utilizados para resolver problemas do nosso dia a dia.
Como trabalho em um almoxarifado, consegui relacionar vários assuntos da disciplina com a minha rotina profissional, principalmente na organização de informações, no controle de estoque e na possibilidade de automatizar algumas tarefas.
A disciplina me ajudou a enxergar novas possibilidades dentro da computação e despertou ainda mais meu interesse em aprender programação e desenvolver soluções que possam ser úteis tanto na faculdade quanto no trabalho. </p>

**Antonio Igor Campelo Mendes:**
<p align="justify"> Quando comecei Fundamentos de Computação, não imaginava o quanto ia aprender. Descobri como uma máquina funciona por dentro, o que acontece por trás da tela quando usamos o computador, e isso mudou a forma como eu enxergo a tecnologia no dia a dia. No começo foi desafiador entender Python, mas, com o decorrer das aulas, foi ficando cada vez mais fácil. Aprendi que todo problema grande fica mais simples quando dividido em partes pequenas, e isso vale também para a vida. Aprendi ainda a ter paciência com o erro: ele não é fracasso, é uma pista de como melhorar. </p>

<p align="justify"> Dois tópicos que achei muito interessantes e úteis foram listas e dicionários, que mostram como organizar e guardar informações de um jeito prático.As aulas foram muito boas, e o professor ensinou muito bem, com calma, bons exemplos e sempre disposto a tirar dúvidas.
Me interessei muito pela programação e quero continuar aprendendo, inclusive outras linguagens, como o R, que é muito importante na engenharia ambiental, área que quero seguir. O Python que aprendemos abriu meus interesses e vai facilitar o aprendizado de outras linguagens. Sou muito grato ao professor e a toda a experiência. </p>

**Iago Gabriel Machado Rodrigues:** 
<p align="justify"> Na disciplina de Fundamentos da Computação, consegui conhecer um pouco sobre como funciona a programação e a importância da computação no nosso dia a dia. Aprendi que, antes de programar, é necessário entender o problema e pensar em maneiras de resolvê-lo. Também tive contato com conceitos de pensamento computacional, algoritmos, pseudocódigo e fluxogramas, que ajudam a organizar as ideias,conheci um pouco da linguagem Python e aprendi sobre variáveis, tipos de dados, operadores e estruturas condicionais, como o if e o else. Também tive contato com listas e dicionários, além de aprender noções básicas sobre hardware, software e o funcionamento dos computadores. Acredito que os conhecimentos adquiridos poderão ser úteis na faculdade e futuramente no mercado de trabalho, principalmente para compreender melhor a tecnologia e suas aplicações.  </p>

**joel cristhian messias de menezes**
<p align="justify">No início da disciplina, vi a diferença entre computação e informática. A computação busca resolver problemas por meio de processos, enquanto a informática trabalha com o tratamento automático das informações. Também estudamos o pensamento computacional, que é basicamente dividir problemas em partes menores, identificar os padrões e organizar etapas para encontrar soluções. Um exemplo foi a máquina de misto, que para funcionar, é preciso dizer exatamente que ela deve fazer, passo a passo. Nesse conteúdo, também conhecemos as variáveis, os tipos de dados, as boas práticas e o versionamento de códigos. </p>
<p align="justify">Depois, vi como funciona os computadores, entendendo que o hardware corresponde à parte física (chutar) e o software aos programas (xingar). Conhecemos o modelo de Von Neumann, no qual dados e instruções ficam armazenados na mesma memória, além dos barramentos, que permitem a comunicação entre os componentes. Na programação, vi a importância de organizar as ideias usando pseudocódigo e fluxogramas. Também trabalhamos com Python, aprendendo operadores, estruturas condicionais como "if", "elif", "else" e "match case", além da refatoração, que melhora o código sem alterar sua função. </p>
<p align="justify">Outro assunto estudado foram as bases numéricas: binária, octal, decimal e hexadecimal. A princípio, foi dificil fazer as convenções corretas, mas com a prática foi possivel aprender.  Também sobre a tabela ASCII e as listas em Python, que permitem armazenar e modificar vários valores, sendo bem útil para quem precisa agilidade. Além disso, conheci os tipos de software, divididos em sistema, aplicação e programação. </p>
<p align="justify">Por fim, vi os dicionários, que organizam dados em pares de chave e valor, e as metodologias ágeis, como Scrum e Kanban, utilizadas para organizar e acompanhar projetos. Também vi o ciclo de vida de um software, desde o planejamento até os testes e a manutenção, além dos diferentes paradigmas de programação e sua importância para o mercado de trabalho na área da computação. </p>

**Sostenes Santos e Santos**
<p align="justify">Antes de cursar Fundamentos da Computação, eu enxergava a tecnologia apenas como usuário e achava que desenvolver sistemas era um processo puramente técnico. Com o passar das aulas, mudei completamente essa visão: descobri que o verdadeiro trabalho começa no raciocínio lógico, analisando um problema complexo e desenhando o caminho para resolvê-lo antes mesmo de digitar qualquer comando.
Ferramentas como fluxogramas e pseudocódigo se tornaram meus principais aliados para colocar as ideias no papel e evitar erros bobos. Quando partimos para a prática em Python, foi muito gratificante ver a lógica ganhar vida através de variáveis, estruturas de decisão, listas e dicionários. Além disso, aprender sobre organização de código, refatoração e o uso do GitHub me mostrou como o trabalho colaborativo funciona no mundo real da programação.
A parte teórica sobre arquitetura de computadores, funcionamento de hardware, memória, sistemas numéricos e tabela ASCII trouxe uma clareza que eu nunca tive sobre como a máquina realmente interpreta o que fazemos.Confesso que lidar com bases diferentes — especialmente binário e hexadecimal — exigiu bastante paciência e treino até que o raciocínio ficasse natural, mas os exercícios práticos foram fundamentais para destravar esse conteúdo.
Entender também sobre metodologias ágeis, ciclo de vida de software e o mercado de TI fechou o semestre com chave de ouro, conectando a sala de aula com a profissão. Hoje me sinto muito mais preparado e confiante: não tenho mais medo de encarar problemas difíceis, pois aprendi a manter a calma, estruturar cada etapa e transformar ideias em soluções reais, tanto na vida acadêmica quanto nos desafios profissionais que virão.
