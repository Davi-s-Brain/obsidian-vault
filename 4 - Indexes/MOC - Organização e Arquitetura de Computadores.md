---
tags:
  - index
  - moc
date: 2026-09-10
atualizado: 2026-10-13
matéria: OAC II
cards-deck: OAC II
---

# Organização e Arquitetura de Computadores — OAC II

> [!info] MOC
> Mapa de estudo da matéria. Cada nota é um tópico atômico com conteúdo, flashcards (baralho `OAC II`) e links internos.

---

## Fluxo de estudo

Siga a ordem para construir o conhecimento incrementalmente. Cada nota aponta para a que veio antes e a que vem depois.

| #   | Tópico             | Resumo                                                              | Cards                            |     |
| --- | ------------------ | ------------------------------------------------------------------- | -------------------------------- | --- |
| 1   | [[Introdução]]     | Arquitetura vs organização, ciclo de instrução, Lei de Amdahl       | [[Introdução#Ação\|7 cards]]     |     |
| 2   | [[Pipeline]]       | Sobreposição de estágios, hazards e soluções (forwarding, previsão) | [[Pipeline#Ação\|7 cards]]       |     |
| 3   | [[Branch desvio]]  | Hazard de controle aprofundado: mitigações, loop buffer, previsão   | [[Branch desvio#Ação\|7 cards]]  |     |
| 4   | [[Risc X Cisc]]    | CISC vs RISC: janelas de registradores, hardware puro, NoOp         | [[Risc X Cisc#Ação\|7 cards]]    |     |
| 5   | [[Superescalares]]      | Execução paralela de instruções independentes (ILP)                 | [[Superescalares#Ação\|10 cards]] |     |
| 6   | [[Processamento Paralelo]] | Taxonomia de Flynn, sistemas SMP, NUMA, clusters e memória distribuída | [[Processamento Paralelo#Ação\|9 cards]] |     |
| 7   | [[Coerência de Cache]] | Protocolos de diretório e snooping, write-invalidate, soluções HW/SW | [[Coerência de Cache#Ação\|7 cards]] |     |
| 8   | [[Multithreading]] | Processo vs thread, criação leve, concorrência vs paralelismo, SMT  | [[Multithreading#Ação\|7 cards]] |     |
| 9   | [[Desempenho do hardware]] | Equação de desempenho, níveis de paralelismo e hierarquia de cache | [[Desempenho do hardware#Ação\|3 cards]] |     |
| 10  | [[Clusters]] | Alta disponibilidade, escalabilidade, tipos de servidores e NUMA | [[Clusters#Ação\|4 cards]] |     |
| 11  | [[Computacao vetorial]] | SIMD, processador matricial, registradores vetoriais e GPUs | [[Computacao vetorial#Ação\|3 cards]] |     |

---

## Mapa conceitual

```
Introdução
├── Ciclo de instrução / desempenho
└── Pipeline
    ├── Hazards estruturais
    ├── Hazards de dados → Forwarding
    └── Hazards de controle → Branch desvio
                            ├── Múltiplos fluxos
                            ├── Busca antecipada
                            ├── Previsão (nunca/sempre)
                            └── Loop buffer
└── Risc X Cisc
    ├── CISC → UC microprogramada
    └── RISC → registradores, pipeline, NoOp
        └── Superescalares
            ├── 2+ pipelines em paralelo
            ├── ILP (paralelismo no nível de instrução)
            ├── Dependência de saída / antidependência
            └── Política de iniciação (ordem/f.d.ordem)
└── Processamento Paralelo
    ├── Taxonomia de Flynn (SISD, SIMD, MIMD)
    ├── SMP (UMA) — memória compartilhada simétrica
    ├── NUMA / Clusters — memória distribuída
    ├── Coerência de Cache
    │   ├── Protocolos de diretório (centralizado, larga escala)
    │   ├── Protocolos de monitoração/snooping (barramento, baixa latência)
    │   └── Write-invalidate (múltiplos leitores, um escritor)
    └── Multithreading
        ├── Processo vs Thread (recursos vs execução)
        ├── Criação leve (pthread_create vs fork)
        ├── Concorrência (time-slicing) vs Paralelismo (multi-core)
        └── SMT / Hyper-Threading (múltiplas threads por core)
```

---

## Conexões entre notas

- [[Introdução]] introduz o ciclo de instrução → [[Pipeline]] sobrepe os estágios
- [[Pipeline]] define o hazard de controle → [[Branch desvio]] detalha mitigações
- [[Pipeline]] usa branch prediction como solução → [[Branch desvio]] é o aprofundamento
- [[Risc X Cisc]] assume pipeline e branch prediction como pressupostos → [[Pipeline]] e [[Branch desvio]] são pré-requisitos
- [[Risc X Cisc]] contrasta com o conceito de arquitetura/organização de [[Introdução]]
- [[Superescalares]] estende [[Pipeline]] (2+ pipelines) e [[Risc X Cisc]] (mais comum em RISC), limitado pelos hazards de [[Branch desvio]]
- [[Processamento Paralelo]] escala o paralelismo de [[Superescalares]] (intra-core) para múltiplos processadores/nós; Lei de Amdahl de [[Introdução]] limita o ganho
- [[Coerência de Cache]] é requisito para [[Processamento Paralelo]] (SMP/NUMA) — garante visão consistente da memória entre processadores
- [[Multithreading]] fornece o modelo de execução leve que [[Processamento Paralelo]] e [[Superescalares]] (via SMT) utilizam para explorar TLP
- [[Provas antigas]] - são as provas antigas

---

## Aulas-fonte (arquivo bruto)

> [!example] Origens das notas — rascunhos preservados em `2 - Referências/Aula Bruta/`

| Aula     | Nota bruta                                                              | Nota principal                       |
| -------- | ----------------------------------------------------------------------- | ------------------------------------ |
| AULA 1   | [[2 - Referências/Aula Bruta/Introdução\|Introdução]]                   | [[Introdução]]                       |
| AULA 2   | [[2 - Referências/Aula Bruta/Branch desvio\|Branch desvio]]             | [[Branch desvio]]                    |
| AULA 3   | [[2 - Referências/Aula Bruta/Risc X Cisc\|Risc X Cisc]]                 | [[Risc X Cisc]]                      |
| Pipeline | [[2 - Referências/Aula Bruta/Pipeline\|Pipeline]]                       | [[Pipeline]]                         |
| AULA 4   | [[2 - Referências/Aula Bruta/RISC Superescalares\|RISC Superescalares]] | [[Risc X Cisc]] + [[Superescalares]] |
| AULA 5   | [[2 - Referências/Aula Bruta/Processamento Paralelo\|Processamento Paralelo]] | [[Processamento Paralelo]]           |
| AULA 6   | [[2 - Referências/Aula Bruta/Processadores Paralelos II\|Processadores Paralelos II]] | [[Coerência de Cache]] + [[Multithreading]] + [[Processamento Paralelo]] (clusters) |
| Clusters II | [[2 - Referências/Aula Bruta/Clusters II\|Clusters II]] | [[Clusters]] + [[Computacao vetorial]] |
| Computação Vetorial | [[2 - Referências/Aula Bruta/Computação Vetorial\|Computação Vetorial]] | [[Computacao vetorial]] + [[Desempenho do hardware]] |

---

## Pendências

- [ ] Revisar `[[Introdução]]`: pendência de estudo "organização do processador e unidade de controle"
- [ ] Sincronizar cards do baralho OAC II (53 cards: 7 + 7 + 7 + 7 + 10 + 9 + 7 + 7)