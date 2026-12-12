# Planejador de Estudos

Avaliação P3, Desafio Computacional: da ideia à solução. Área: **Educação**.

## Identificação

| Item | Preencher |
|---|---|
| Instituição | Universidade federal do Maranhão|
| Curso | Bacharel interdisciplinar em ciência e tecnologia|
| Integrante 1 | _nome completo_ |
| Integrante 2 | _nome completo_ |
| Integrante 3 | _nome completo_ |
| Integrante 4 (opcional) | _nome completo_ |
| Integrante 5 (opcional) | _nome completo_ |

## Etapa 1: Compreensão do problema

**Problema.** Estudantes acumulam provas e trabalhos de várias disciplinas e têm dificuldade de decidir o que estudar primeiro. Com isso, podem perder prazos ou deixar o mais importante para a última hora.

**Beneficiados.** Estudantes do ensino superior, técnico e médio, em especial quem concilia estudo e trabalho.

**Contribuição da computação.** O programa guarda as atividades, calcula a prioridade de cada uma com o mesmo critério e monta um plano para as horas disponíveis no dia.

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

### Fluxograma

```mermaid
flowchart TD
    A([Início]) --> B[Carregar tarefas.json]
    B --> C[/Mostrar menu e ler opção/]
    C --> D{Opção}
    D -->|1| E[Cadastrar tarefa e salvar]
    D -->|2| F[Ordenar e listar pendentes]
    D -->|3| G[Ler horas livres e montar plano]
    D -->|4| H[Marcar como concluída e salvar]
    D -->|inválida| C
    D -->|0| I([Fim])
    E --> C
    F --> C
    G --> C
    H --> C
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

Cada integrante escreve o próprio testemunho. Perguntas de apoio: o que aprendi? Qual parte foi mais difícil? Onde usarei isso?

**Integrante 1 (_nome_):** _escrever aqui_

**Integrante 2 (_nome_):** _escrever aqui_

**Integrante 3 (_nome_):** _escrever aqui_

**Integrante 4 (_nome_):** _escrever aqui_

**Integrante 5 (_nome_):** _escrever aqui_
