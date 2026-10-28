---
date: 2026-10-13
time: 10:15
tags:
  - arquitetura
  - computadores
  - threads
  - processos
  - paralelismo
  - sistema-operacional
status: rascunho
source:
matéria: OAC II
aliases:
  - multithreading
  - threads
  - processo vs thread
  - fork
cards-deck: OAC II
flashcards:
  q-p9bc: { nid: 1791931218619, hash: 3ac99zmu, sync: hsfhgxw6 }
  q-new2: { nid: 1791931218669, hash: qstqshqj, sync: usekz2zr }
  q-new3: { nid: 1791931218719, hash: h37ejezd, sync: b3tzyinp }
  q-new4: { nid: 1791931218769, hash: jndseaka, sync: bmces3uf }
  q-new5: { nid: 1791931218819, hash: 6d9c8wmw, sync: p6rw64nm }
  q-new6: { nid: 1791931218869, hash: kfy544b5, sync: 8kd6bgmd }
  q-new7: { nid: 1791931218919, hash: qzhwwhnd, sync: krcabygf }
---

# Multithreading

## Resumo
Uma thread é a unidade básica de execução dentro de um processo. Múltiplas threads compartilham o espaço de endereçamento e recursos do processo pai, permitindo concorrência leve — mas **multithreading não é paralelismo verdadeiro** em single-core: o SO alterna a execução entre threads (time-slicing).

## Conteúdo

### Processo vs. Thread

| Conceito | Processo | Thread |
| --- | --- | --- |
| **Definição** | Programa em execução; unidade de alocação de recursos (memória, arquivos, sockets). | Linha de execução dentro do processo; unidade de escalonamento da CPU. |
| **Recursos** | Próprio espaço de endereçamento, descritores de arquivo, PID. | Compartilha código, dados globais, heap, arquivos abertos do processo. |
| **Privado** | — | Pilha (stack), registradores, contador de programa, variáveis locais. |
| **Criação** | `fork()` / `CreateProcess()` — **caro** (copia estruturas do kernel, espaço de endereçamento). | `pthread_create()` / `CreateThread()` — **barato** (só aloca pilha e contexto de registradores). |
| **Comunicação** | IPC (pipes, sockets, memória compartilhada) — complexo e lento. | Acesso direto a variáveis globais/heap — rápido, mas exige sincronização (mutex, condvar). |

### Multithreading ≠ Paralelismo de Thread
- **Single-core:** Uma única CPU executa uma thread por vez. O escalonador alterna contextos (troca de registradores + ponteiro de pilha) — *concorrência*, não paralelismo.
- **Multi-core:** Threads diferentes podem rodar simultaneamente em cores distintos → paralelismo real.
- **Ganho mesmo em single-core:** Latência de I/O disfarçada (enquanto uma thread bloqueia, outra roda), responsividade de UI, estruturação de código.

### Fork de Processo vs. Criação de Thread
- **`fork()`:** Processo pai cria filho *quase idêntico* (cópia *copy-on-write* das páginas de memória). Demorado; usado para isolamento (ex.: servidores *prefork*, sandboxing).
- **Thread:** Criação em microssegundos; overhead de contexto ~100–1000× menor que `fork()`. Ideal para tarefas cooperativas de curta duração.

### Níveis de Paralelismo (Recapitulando)
1. **Nível de Instrução (ILP):** Pipeline, superescalar — dentro de uma thread.
2. **Nível de Thread (TLP):** Múltiplas threads em um core (SMT/Hyper-Threading) ou entre cores.
3. **Nível de Processo:** Múltiplos processos (isolados), comunicando via IPC.
4. **Nível de Sistema:** Múltiplos computadores (clusters, grids).

## Conexões
- [[Processamento Paralelo]] — escala threads para múltiplos processadores/nós (MIMD)
- [[Superescalares]] — ILP dentro de uma thread; SMT expõe múltiplas threads ao hardware
- [[Pipeline]] — hazards de dados/controle afetam cada thread independentemente
- [[Introdução]] — ciclo de instrução por thread; Lei de Amdahl limita ganho com mais threads

## Ação

Qual a diferença fundamental entre processo e thread?::Processo é unidade de alocação de recursos (memória isolada); thread é unidade de execução que compartilha memória e recursos do processo pai.
^q-new1
^q-p9bc

Por que criar uma thread é muito mais barato que criar um processo (`fork`)?::Thread só aloca pilha e registradores; `fork` copia estruturas do kernel e mapeamento de memória (mesmo com COW).
^q-new2

O que as threads de um mesmo processo compartilham?::Código (text segment), dados globais/estáticos, heap, descritores de arquivo abertos, sinal handlers.
^q-new3

O que cada thread tem de privado?::Pilha (stack), registradores (incl. PC, SP), variáveis locais, estado de erro (errno), prioridade de escalonamento.
^q-new4

Multithreading em single-core é paralelismo verdadeiro?::Não. É concorrência por time-slicing: o SO alterna a execução entre threads. Paralelismo real requer múltiplos cores.
^q-new5

Qual a vantagem de multithreading mesmo sem paralelismo de hardware?::Esconde latência de I/O (enquanto uma thread bloqueia, outra roda), melhora responsividade e estrutura o código em tarefas cooperativas.
^q-new6

Como threads se comunicam entre si?::Acesso direto a variáveis globais/heap compartilhado — rápido, mas exige sincronização explícita (mutex, semáforos, variáveis de condição).
^q-new7

---

# Referências
- Aula: OAC II - Processadores Paralelos II
- Patterson & Hennessy — Organização e Projeto de Computadores
- Silberschatz, Galvin & Gagne — Operating System Concepts