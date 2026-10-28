---
date: 2026-10-27
time: 14:00
tags:
  - arquitetura
  - computadores
  - desempenho
  - cache
  - multicore
status: rascunho
source:
matéria: OAC II
aliases:
  - desempenho do hardware
  - equação do desempenho
  - hierarquia de cache
  - multicore
cards-deck: OAC II
---

# Desempenho do Hardware

## Resumo
Análise cuantitativa do desempenho de computadores através da equação fundamental de tempo de execução, explorando níveis de paralelismo (instrução, thread, processo), hierarquia de cache e arquiteturas multicore.

## Conteúdo
- **Equação de Desempenho:**
  $$\text{Tempo de Execução} = \text{Número de Instruções} \times \text{CPI} \times \text{Taxa do Relógio}$$
- **Níveis de Paralelismo:**
  - **Instrução:** Pipelining, Superscalar, SMT (Simultaneous Multithreading).
  - **Thread:** Múltiplos fluxos concorrentes.
  - **Processo:** Sistemas multiprocessados e distribuídos.
- **Hierarquia de Cache e Organização Multicore:**
  - **Cache L1:** Dividida em L1 para dados (leitura e escrita, sujeito a problemas de coerência) e L1 para instruções (somente leitura).
  - **Cache L2 / L3:** Mais próximos do processador, rápidos e caros; crescimento vertical e expansão de núcleos (*multicore*).
  - **Lógica de Controle:** Maior área do chip dedicada à coordenação e controle em arquiteturas complexas.

## Conexões
- [[Pipeline]] — base de desempenho por sobreposição
- [[Superescalares]] — execução de múltiplas instruções por ciclo
- [[Coerência de Cache]] — sincronização de dados em L1/L2

## Ação

Qual a fórmula fundamental para o cálculo do tempo de execução de um programa no hardware?::Tempo de Execução = Número de Instruções × CPI × Taxa do Relógio.
^q-dh01

Qual a diferença funcional entre a cache L1 de dados e a cache L1 de instruções?::A cache L1 de dados suporta leitura e escrita (exigindo controle de coerência), enquanto a cache L1 de instruções é somente para leitura.
^q-dh02

Quais são os principais mecanismos para introduzir paralelismo em nível de instrução (ILP)?::Pipelining, Superscalar e SMT (Simultaneous Multithreading).
^q-dh03

---

# Referências
- Notas de Aula — OAC II (Desempenho do Hardware).
