---
date: 2026-10-25
time: 12:00
tags:
  - arquitetura
  - computadores
  - clusters
  - alta-disponibilidade
  - numa
status: rascunho
source:
matéria: OAC II
aliases:
  - clusters
  - clustering
  - servidores em cluster
  - NUMA
cards-deck: OAC II
flashcards:
  q-ai92: { nid: 1792950324106, hash: n3bzktkj, sync: uepb926c }
  q-s3y4: { nid: 1792950324154, hash: fpvi8uni, sync: qmtjx55y }
  q-h2ry: { nid: 1792950324204, hash: jpc9gh2c, sync: rcxxcwki }
  q-g5av: { nid: 1792950324253, hash: dy4aqf2h, sync: ct7ci4gk }
---

# Clusters

## Resumo
Sistemas de computação distribuídos que interconectam múltiplos nós independentes para prover alto desempenho, escalabilidade e alta disponibilidade sob a ilusão de uma máquina única.

## Conteúdo
- **Características fundamentais:** Escalabilidade, desempenho, confiabilidade e tolerância a falhas (trade-offs entre os atributos).
- **Tipos de Servidores e Métodos de Clustering:**
  - **Secundário passivo (passive standby):** Um servidor secundário assume em caso de falha. Fácil implementação, mas custo alto (servidor secundário indisponível para outras tarefas).
  - **Secundário ativo:** O servidor secundário também executa tarefas de processamento. Custo reduzido, mas com complexidade aumentada.
  - **Servidores separados:** Discos próprios com cópia contínua dos dados do primário para o secundário. Alta disponibilidade, mas com grande sobrecarga de rede.
  - **Servidores conectados aos discos:** Discos compartilhados ou ligados de forma que outro servidor os assume em caso de falha. Carga de rede reduzida, requer RAID ou espelhamento.
  - **Servidores compartilham discos:** Acesso simultâneo aos mesmos discos. Baixa carga de rede e risco reduzido, requer software de gerenciamento de bloqueio (*lock manager*).
- **Sistemas Operacionais em Clusters:**
  - Gerenciamento de falhas, detecção de nós e balanceamento de carga para manter a ilusão de sistema coeso.
- **NUMA (Non-Uniform Memory Access):**
  - Evolução frente ao gargalo de barramento do SMP, onde cada nó possui memória própria com acesso não uniforme e coerência gerenciada por hardware.

## Conexões
- [[Processamento Paralelo]] — arquiteturas SMP e memória distribuída
- [[Coerência de Cache]] — sincronização de memória em sistemas multiprocessados

## Ação

Qual o principal objetivo de um cluster de computadores?::Prover alta disponibilidade, escalabilidade e desempenho sob a ilusão de uma máquina única.
^q-cl01
^q-ai92

Qual a principal desvantagem do método de clustering por secundário passivo (*passive standby*)?::Custo alto, pois o servidor secundário fica ocioso e indisponível para processamento geral.
^q-cl02
^q-s3y4

No modelo em que os servidores compartilham discos simultaneamente, o que é necessário para evitar conflitos de acesso?::Software de gerenciamento de bloqueio (*lock manager*), normalmente associado a RAID ou espelhamento.
^q-cl03
^q-h2ry

O que caracteriza a arquitetura NUMA (*Non-Uniform Memory Access*) em sistemas multiprocessados?::Cada nó possui sua própria memória principal com tempos de acesso não uniformes, mitigando o gargalo de barramento do SMP.
^q-cl04
^q-g5av

---

# Referências
- Notas de Aula — OAC II (Clusters II).
