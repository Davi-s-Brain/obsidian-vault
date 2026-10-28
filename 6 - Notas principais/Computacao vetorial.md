---
date: 2026-10-27
time: 14:00
tags:
  - arquitetura
  - computadores
  - processamento-vetorial
  - ponto-flutuante
  - gpu
status: rascunho
source:
matéria: OAC II
aliases:
  - computação vetorial
  - processamento vetorial
  - processador matricial
  - GPUs
cards-deck: OAC II
flashcards:
  q-fcz7: { nid: 1792950338883, hash: utaqm5w5, sync: pk9pb6vi }
  q-2bbi: { nid: 1792950338933, hash: wbxcf88y, sync: vnc8r38k }
  q-fuyv: { nid: 1792950338984, hash: g9ev85hb, sync: 3tun2ykk }
---

# Computação Vetorial

## Resumo
Arquiteturas de processamento baseadas em registradores vetoriais e processadores matriciais que executam operações aritméticas de ponto flutuante item a item em grandes conjuntos de dados, otimizadas para supercomputadores e GPUs.

## Conteúdo
- **Processador Matricial:** Arquitetura focada em blocos vetoriais que não inclui necessariamente um processador escalar tradicional, executando diretamente as partes vetoriais dos programas.
- **Registradores Vetoriais:** Valores armazenados de forma contínua na memória, permitindo operações vetorizadas de item a item (SIMD - Single Instruction, Multiple Data).
- **Abordagens de Hardware:**
  - **ALU com pipeline:** Registradores de entrada alimentam uma ALU encadeada em estágios encadeados.
  - **ALUs paralelas:** Múltiplas unidades operando em paralelo.
- **Papel das GPUs:** Atuam na otimização de E/S e computação gráfica de alto desempenho, escalando o processamento paralelo massivo.

## Conexões
- [[Pipeline]] — sobreposição de estágios em hardware
- [[Superescalares]] — execução paralela de instruções (ILP)
- [[Desempenho do hardware]] — métricas e hierarquia de cache

## Ação

Qual o foco de um processador matricial na computação vetorial?::Executar diretamente as partes vetoriais dos programas, sem incluir necessariamente um processador escalar tradicional.
^q-fcz7

Como os valores são organizados nos registradores vetoriais para operações item a item?::Ficam armazenados de forma contínua na memória, permitindo processamento SIMD eficiente.
^q-2bbi

Qual o papel principal das GPUs na arquitetura moderna?::Otimização de E/S e processamento gráfico/paralelo massivo de alto desempenho.
^q-fuyv

---

# Referências
- Notas de Aula — OAC II (Computação Vetorial).
