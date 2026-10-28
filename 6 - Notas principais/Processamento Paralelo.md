---
date: 2026-10-13
time: 10:30
tags:
  - arquitetura
  - computadores
  - processamento-paralelo
  - smp
  - numa
status: rascunho
source:
matéria: OAC II
aliases:
  - processamento paralelo
  - taxonomia de flynn
  - SMP
  - NUMA
  - UMA
cards-deck: OAC II
flashcards:
  q-qv2w: { nid: 1791330682609, hash: 9jxq8bpg, sync: 9qp43p5m }
  q-54kj: { nid: 1791330682632, hash: pnhmci88, sync: 3wbk8vmp }
  q-2itn: { nid: 1791330682657, hash: de9b2g9a, sync: wnvwcgaa }
  q-jfz6: { nid: 1791330682683, hash: 9ir7isrc, sync: mf95yyq5 }
  q-nvm4: { nid: 1791330682708, hash: pfwy66pk, sync: d6pxbh5g }
  q-pvwr: { nid: 1791330682733, hash: 9xzitv9m, sync: 782pth5v }
  q-5xnh: { nid: 1791931212195, hash: kxw85u3v, sync: tsmne86m }
  q-new2: { nid: 1791931212244, hash: 8jahbv7y, sync: 97ri43yq }
  q-new3: { nid: 1791931212294, hash: 6dcxep7t, sync: mjb2k5sk }
---

# Processamento Paralelo

## Resumo
Paralelismo em nível de sistema computacional através de múltiplos processadores. Classifica-se pela Taxonomia de Flynn e pela arquitetura de acesso à memória (UMA/SMP vs NUMA/Clusters), exigindo suporte do Sistema Operacional para coerência, sincronização e tolerância a falhas.

## Conteúdo

### Taxonomia de Flynn
Classificação baseada no fluxo de instruções e dados:
- **SISD (Single Instruction, Single Data):** Uniprocessador tradicional.
- **SIMD (Single Instruction, Multiple Data):** Processamento vetorial/matricial e GPUs (mesma instrução aplicada a múltiplos dados simultaneamente).
- **MISD (Multiple Instruction, Single Data):** Raro; múltiplos fluxos de instruções operam sobre o mesmo dado (ex.: sistemas tolerantes a falhas).
- **MIMD (Multiple Instruction, Multiple Data):** Múltiplos processadores executando instruções distintas sobre dados distintos.
  - *Memória Compartilhada:* SMP (Symmetric Multiprocessors).
  - *Memória Distribuída:* Clusters e nós independentes conectados por rede.

> [!note] ✏️ Correção sobre a nota bruta
> Na anotação bruta, SMP e NUMA foram listados sob MISD, mas pertencem rigorosamente à categoria **MIMD** (Multiple Instruction, Multiple Data).

### Modelos de Acesso à Memória

| Modelo | Nome | Características |
| --- | --- | --- |
| **UMA** | *Uniform Memory Access* | Todos os processadores acessam a memória compartilhada com o mesmo tempo/latência de acesso (ex.: SMP clássico via barramento). |
| **NUMA** | *Non-Uniform Memory Access* | A memória é particionada fisicamente entre nós; o tempo de acesso varia se a memória for local ou remota (outro nó). |
| **Cluster** | *Memória Distribuída* | Computadores completos (CPU, memória local, I/O) interconectados via rede de alta velocidade (sem espaço de endereçamento compartilhado por hardware). |

### Multiprocessamento Simétrico (SMP)
- Dois ou mais processadores idênticos (simétricos) compartilhando a mesma memória principal e dispositivos de I/O.
- Comunicação de baixo custo e alta velocidade via barramento/memória compartilhada.
- **Processos cooperantes:** Compartilham regiões de memória mas demandam mecanismos rígidos de sincronização (locks, semáforos) e coerência de cache.
- **Vantagens:** Escalabilidade incremental e melhor custo-benefício que mainframes proprietários.

### Papel do Sistema Operacional
- **Escalonamento & Sincronização:** Distribuição de tarefas sem contenção ou starvation.
- **Gerenciamento de Memória & Coerência:** Evitar inconsistências de dados em caches locais.
- **Tolerância a Falhas:** Capacidade de isolar processadores/nós com defeito sem derrubar o sistema.

### Clusters
Surgiram em meados de 1990 como alternativa a SMP para alto desempenho e alta disponibilidade, com melhor relação custo-benefício — grupo de computadores completos (CPU, memória local, I/O) interconectados por rede de alta velocidade.

**Arquitetura em três camadas (Buyya, 1999):**
- **Camada de aplicação:** Onde a aplicação roda (paralelizada via MPI, PVM, etc.).
- **Camada de middleware:** Camada intermediária que gerencia comunicação, escalonamento global, checkpoint/migração; "engoloba" todas as máquinas e processos, fazendo parecer um único sistema.
- **Camada de infraestrutura:** Nós interconectados pela rede (switch de baixa latência, ex.: Myrinet, InfiniBand, Ethernet 10Gb+).

> [!note] Ponto crítico
> A **placa de rede / interconnect** é o componente vital — latência e largura de banda da rede determinam a escalabilidade do cluster.

**Características-chave:**
- Memória distribuída (cada nó tem endereçamento próprio; sem memória compartilhada por hardware).
- Tolerância a falhas nativa: falha de um nó não derruba o cluster (failover, checkpoint/restart).
- Programação explícita de passagem de mensagens (MPI) ou modelo PGAS (UPC, Co-Array Fortran).

## Conexões
- [[Superescalares]] — paralelismo em nível de instrução (ILP) dentro de um único chip/core
- [[Pipeline]] — sobreposição temporal de instruções em unidades de execução
- [[Introdução]] — ciclo de instrução e limites da Lei de Amdahl em sistemas com múltiplos núcleos

## Ação

Qual é a diferença entre SISD, SIMD e MIMD na Taxonomia de Flynn?::SISD usa 1 fluxo de instrução e 1 de dado; SIMD aplica 1 instrução a vários dados (vetorial); MIMD executa múltiplas instruções em múltiplos dados.
^q-qv2w

O que caracteriza um sistema SMP (Multiprocessador Simétrico)?::Dois ou mais processadores idênticos compartilhando a mesma memória principal e I/O, controlados por um único SO.
^q-54kj

Qual a diferença no tempo de acesso entre UMA e NUMA?::No UMA o tempo de acesso a qualquer endereço de memória é constante e igual para todos os processadores; no NUMA o acesso à memória local é mais rápido que à memória de nós remotos.
^q-2itn

O que são processos cooperantes em arquitetura paralela?::Processos que cooperam na execução de um programa compartilhando espaço de memória, exigindo mecanismos de sincronização.
^q-jfz6

Como um cluster difere de um sistema SMP?::Cluster utiliza memória distribuída (cada nó é um computador completo conectado em rede), enquanto o SMP compartilha fisicamente a mesma memória principal.
^q-nvm4

Quais são os principais desafios do Sistema Operacional em sistemas multiprocessados?::Sincronização de tarefas, gerenciamento de memória/coerência de cache e tolerância a falhas.
^q-pvwr

Quais são as três camadas da arquitetura de cluster (Buyya, 1999)?::Camada de aplicação (código paralelo), middleware (comunicação, escalonamento global, checkpoint), infraestrutura (nós interconectados por rede de alta velocidade).
^q-new1
^q-5xnh

Por que o interconnect de rede é o componente mais crítico em um cluster?::Latência e largura de banda da rede determinam diretamente a escalabilidade e o desempenho de aplicações paralelas baseadas em passagem de mensagens.
^q-new2

Como a tolerância a falhas difere entre cluster e SMP?::No cluster, falha de um nó é isolada (failover, checkpoint/restart); no SMP, falha de um processador ou da memória compartilhada costuma derrubar o sistema inteiro.
^q-new3

---

# Referências
- Aula: OAC II - Processamento Paralelo
- Patterson & Hennessy — Organização e Projeto de Computadores
