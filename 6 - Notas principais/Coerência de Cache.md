---
date: 2026-10-13
time: 10:00
tags:
  - arquitetura
  - computadores
  - cache
  - coerencia
  - multiprocessadores
status: rascunho
source:
matéria: OAC II
aliases:
  - coerência de cache
  - cache coherence
  - protocolos de coerência
  - snooping
  - diretório
cards-deck: OAC II
flashcards:
  q-i8hs: { nid: 1791931222769, hash: 6iqhrc53, sync: ctg9inn9 }
  q-new2: { nid: 1791931222819, hash: uq8e8s84, sync: tawdqrxd }
  q-new3: { nid: 1791931222869, hash: xgiffc4q, sync: wfjituw4 }
  q-new4: { nid: 1791931222919, hash: 6eq8z42t, sync: jwccwh9f }
  q-new5: { nid: 1791931222969, hash: qw82hqzz, sync: zv8n6qyb }
  q-new6: { nid: 1791931223019, hash: u7yiegab, sync: aycgx2ma }
  q-new7: { nid: 1791931223069, hash: qu3qp9an, sync: 64bsivxt }
---

# Coerência de Cache

## Resumo
Em sistemas multiprocessados, múltiplas cópias de um mesmo dado podem residir em caches locais de diferentes processadores. A coerência de cache garante que todos os processadores observem uma visão consistente da memória, definindo regras para propagação e invalidação de escritas.

## Conteúdo

### O Problema da Coerência
- **Múltiplas cópias:** Cada processador tem seu cache privado com cópias de blocos de memória compartilhada.
- **Inconsistência:** Uma escrita em um cache não é automaticamente visível aos outros caches → leituras subsequentes retornam dados *stale* (desatualizados).
- **Política Write-back agrava:** O bloco modificado fica apenas no cache local até ser expulso; outros processadores veem valor antigo na memória principal.
- **Política Write-through propaga:** Toda escrita vai à memória, mas gera tráfego excessivo no barramento/memória.

### Soluções por Software
- **Compilador/SO detectam conflitos em tempo de compilação.**
- **Complexidade migrada do hardware para o software.**
- **Decisões conservadoras** → uso ineficiente do cache (ex.: marcar dados compartilhados como *non-cacheable*).

### Soluções por Hardware — Protocolos de Coerência
| Abordagem | Descrição | Vantagem |
| --- | --- | --- |
| **Protocolos de diretório** | Um diretório central (na memória principal) rastreia quais caches têm cópia de cada bloco e seu estado. Requisições consultam o diretório. | Escala para sistemas grandes (muitos processadores), pois evita broadcast; adequado a cargas predominantemente de leitura. |
| **Protocolos de monitoração (Snooping)** | Todos os caches monitoram o barramento compartilhado; ao ver uma transação relevante, agem localmente (invalidação ou atualização). | Simples, baixa latência em sistemas de pequeno/médio porte (barramento único). Distribui a responsabilidade entre controladores de cache. |

#### Detalhes: Protocolo de Diretório
- **Contador central:** Diretório armazena estado de cada linha (compartilhada, exclusiva, inválida) e lista de *sharers*.
- **Cria carga central:** O diretório pode virar gargalo; otimizações incluem diretórios distribuídos ou *limited pointer schemes*.
- **Uso típico:** Sistemas de grande escala (NUMA, clusters), onde broadcast não escala.

#### Detalhes: Protocolo de Monitoração (Snooping)
- **Cache reconhece linha compartilhada:** Bits de estado (ex.: MESI) indicam se a linha está em múltiplos caches.
- **Adequado a processadores com compartilhamento frequente.**
- **Responsabilidade distribuída:** Não há diretório central; cada controlador de cache "espião" o barramento.

### Escrita com Invalidação (Write-Invalidate)
- **Modelo mais comum:** Múltiplos leitores, **apenas um escritor** por vez.
- **Fluxo:** Quando um processador escreve, envia sinal de invalidação no barramento; todos os outros caches marcam suas cópias como inválidas.
- **Próxima leitura** dos outros processadores causa *cache miss* → busca versão atualizada na memória ou no cache do escritor (via *intervention*).
- **Vantagem vs. Write-update:** Menor tráfego no barramento (uma invalidação vs. múltiplas atualizações de dados).

## Conexões
- [[Processamento Paralelo]] — SMP/NUMA exigem coerência de cache para funcionar
- [[Superescalares]] — caches L1/L2 dentro do mesmo core também usam protocolos semelhantes (MESI)
- [[Pipeline]] — hazards de dados em nível de memória se relacionam com coerência

## Ação

O que é o problema da coerência de cache em multiprocessadores?::Múltiplos caches privados podem ter cópias divergentes do mesmo bloco de memória; uma escrita em um cache não é visível aos outros automaticamente.
^q-new1
^q-i8hs

Como a política Write-back agrava a incoerência de cache?::O bloco modificado permanece apenas no cache local até ser expulso; a memória principal e outros caches veem valor desatualizado.
^q-new2

Qual a diferença fundamental entre protocolos de diretório e de monitoração (snooping)?::Diretório usa estrutura centralizada que rastreia cópias; snooping faz todos os caches monitorarem o barramento compartilhado sem coordenador central.
^q-new3

Em que cenário protocolos de diretório são preferíveis a snooping?::Sistemas de grande escala (muitos processadores, NUMA, clusters), onde broadcast no barramento não escala.
^q-new4

Como funciona o protocolo de escrita com invalidação (write-invalidate)?::Ao escrever, o processador invalida as cópias nos outros caches; leituras subsequentes forçam busca da versão atualizada (cache miss).
^q-new5

Por que write-invalidate gera menos tráfego que write-update (escrita com atualização)?::Envia apenas sinal de invalidação (pequeno) em vez de propagar o bloco de dados completo a todos os caches compartilhados.
^q-new6

O que o compilador/SO fazem na solução por software para coerência?::Detectam potenciais conflitos de acesso em tempo de compilação e marcam dados compartilhados como não-cacheáveis (conservador, ineficiente).
^q-new7

---

# Referências
- Aula: OAC II - Processadores Paralelos II
- Patterson & Hennessy — Organização e Projeto de Computadores (RISC-V Edition)